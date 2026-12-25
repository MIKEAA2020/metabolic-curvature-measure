#!/usr/bin/env python3
"""Build a reproducible partial support audit for the projected FBA fan.

Target: iJO1366, the primary-biomass face before pFBA/final tie-break,
projected to (PGI, G6PDH2r), over q_glc in [1,5], q_O2 in [5,22].

The runner enumerates primary-value support cells and closed environmental
cells for a declared finite set of projection directions. At every vertex of
the resulting support-cell partition, a support-oracle convex-hull routine
adaptively classifies the pointwise projection as a polygon, segment, or
singleton and checks all of its edge normals. This is useful exploration, but
it does NOT certify the fan inside environmental cell interiors; the emitted
JSON is explicitly marked incomplete. Dual upper planes use exact Fraction
arithmetic on binary-float LP data, while primal feasibility and the primary
face pin remain solver-tolerance numerical checks.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Callable

import cobra
import numpy as np
import scipy.sparse as sp
from cobra.util.array import create_stoichiometric_matrix
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
MODEL_PATH = REPO / "data/bigg_models/iJO1366.json"
OUT_PATH = HERE / "IJO1366_PGI_G6PDH2R_ENVIRONMENTAL_FAN_2026-12-07.json"
PLAN_PATH = HERE / "PROJECTED_FAN_CERTIFICATION_PLAN_2026-12-07.md"

Q_GLC = (Fraction(1), Fraction(5))
Q_O2 = (Fraction(5), Fraction(22))
PRIMARY_GAP_TOL = 1e-6
SUPPORT_GAP_TOL = 1e-6
PROJECTED_DIMENSION_TOL = 1e-6
PRIMAL_RESIDUAL_TOL = 2e-7
MAX_ENVELOPE_ITERATIONS = 80
PLANE_DEDUPE_TOL = 1e-12
MIN_CELL_AREA = Fraction(0)

Point = tuple[Fraction, Fraction]
Plane = tuple[Fraction, Fraction, Fraction]  # a0 + ag*q_glc + ao*q_O2


def frac(x: float | int | Fraction) -> Fraction:
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    return Fraction.from_float(float(x))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def plane_value(p: Plane, x: Point) -> Fraction:
    return p[0] + p[1] * x[0] + p[2] * x[1]


def point_to_float(p: Point) -> tuple[float, float]:
    return float(p[0]), float(p[1])


def clean_polygon(poly: list[Point]) -> list[Point]:
    if not poly:
        return []
    out: list[Point] = []
    for point in poly:
        if not out or point != out[-1]:
            out.append(point)
    if len(out) > 1 and out[0] == out[-1]:
        out.pop()
    # Remove repeated vertices that can be introduced at a multi-line crossing.
    unique: list[Point] = []
    for point in out:
        if point not in unique:
            unique.append(point)
    if len(unique) < 3:
        return unique
    # Preserve cyclic order while dropping collinear intermediate points.
    changed = True
    while changed and len(unique) >= 3:
        changed = False
        reduced: list[Point] = []
        n = len(unique)
        for i, current in enumerate(unique):
            prev = unique[(i - 1) % n]
            nxt = unique[(i + 1) % n]
            cross = ((current[0] - prev[0]) * (nxt[1] - current[1])
                     - (current[1] - prev[1]) * (nxt[0] - current[0]))
            if cross == 0:
                changed = True
            else:
                reduced.append(current)
        if len(reduced) < 3:
            break
        unique = reduced
    return unique


def polygon_area2(poly: list[Point]) -> Fraction:
    if len(poly) < 3:
        return Fraction(0)
    return sum((poly[i][0] * poly[(i + 1) % len(poly)][1]
                - poly[(i + 1) % len(poly)][0] * poly[i][1]
                for i in range(len(poly))), Fraction(0))


def clip_halfplane(poly: list[Point], line: Plane) -> list[Point]:
    """Clip a CCW polygon to line(theta) <= 0, using exact Fraction geometry."""
    if not poly:
        return []
    out: list[Point] = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        fp, fq = plane_value(line, p), plane_value(line, q)
        pin, qin = fp <= 0, fq <= 0
        if pin and qin:
            out.append(q)
        elif pin and not qin:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]),
                        p[1] + t * (q[1] - p[1])))
        elif not pin and qin:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]),
                        p[1] + t * (q[1] - p[1])))
            out.append(q)
    return clean_polygon(out)


def intersect_polygons(a: list[Point], b: list[Point]) -> list[Point]:
    """Intersection of two convex CCW polygons by exact half-plane clipping."""
    result = list(a)
    if len(b) < 3:
        return []
    for i, p in enumerate(b):
        q = b[(i + 1) % len(b)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        # CCW interior is cross((q-p),(x-p)) >= 0; negate for <= 0.
        line = (dx * p[1] - dy * p[0], dy, -dx)
        result = clip_halfplane(result, line)
        if len(result) < 3:
            return []
    return clean_polygon(result)


def lower_envelope_cells(domain: list[Point], planes: list[Plane]) -> list[dict[str, object]]:
    """Closed full-dimensional cells of the lower envelope of affine planes."""
    cells: list[dict[str, object]] = []
    for i, candidate in enumerate(planes):
        poly = list(domain)
        for j, other in enumerate(planes):
            if i == j:
                continue
            # candidate <= other
            diff = (candidate[0] - other[0],
                    candidate[1] - other[1],
                    candidate[2] - other[2])
            if diff == (0, 0, 0):
                continue
            poly = clip_halfplane(poly, diff)
            if len(poly) < 3 or abs(polygon_area2(poly)) <= MIN_CELL_AREA:
                break
        if len(poly) >= 3 and abs(polygon_area2(poly)) > MIN_CELL_AREA:
            cells.append({"plane_index": i, "polygon": poly})
    return cells


def plane_distance_on_domain(a: Plane, b: Plane, domain: list[Point]) -> float:
    return max(abs(float(plane_value(a, x) - plane_value(b, x))) for x in domain)


def add_distinct_plane(planes: list[Plane], candidate: Plane,
                       domain: list[Point]) -> bool:
    for old in planes:
        if plane_distance_on_domain(old, candidate, domain) <= PLANE_DEDUPE_TOL:
            return False
    planes.append(candidate)
    return True


def affine_plane_through(points: list[Point], values: list[float]) -> Plane:
    """Exact plane through three non-collinear (binary-float) value witnesses."""
    if len(points) < 3:
        raise ValueError("Three points are required to determine an affine plane")
    selected = None
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            for k in range(j + 1, len(points)):
                p0, p1, p2 = points[i], points[j], points[k]
                det = (p0[0] * (p1[1] - p2[1])
                       + p1[0] * (p2[1] - p0[1])
                       + p2[0] * (p0[1] - p1[1]))
                if det != 0:
                    selected = (i, j, k)
                    break
            if selected:
                break
        if selected:
            break
    if not selected:
        raise ValueError("Cell vertices are collinear")
    i, j, k = selected
    A = [[Fraction(1), points[z][0], points[z][1]] for z in (i, j, k)]
    b = [frac(values[z]) for z in (i, j, k)]
    # 3x3 Gauss-Jordan solve over rationals.
    aug = [A[r] + [b[r]] for r in range(3)]
    for col in range(3):
        pivot = next(r for r in range(col, 3) if aug[r][col] != 0)
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [v / scale for v in aug[col]]
        for r in range(3):
            if r == col:
                continue
            factor = aug[r][col]
            aug[r] = [aug[r][c] - factor * aug[col][c] for c in range(4)]
    return (aug[0][3], aug[1][3], aug[2][3])


def plane_to_json(p: Plane) -> list[str]:
    return [str(x) for x in p]


def polygon_to_json(poly: list[Point]) -> list[list[float]]:
    return [[float(x), float(y)] for x, y in poly]


def polygon_to_exact_json(poly: list[Point]) -> list[list[str]]:
    return [[str(x), str(y)] for x, y in poly]


def polygon_edges_to_exact_json(poly: list[Point]) -> list[list[list[str]]]:
    return [
        [[str(poly[i][0]), str(poly[i][1])],
         [str(poly[(i + 1) % len(poly)][0]), str(poly[(i + 1) % len(poly)][1])]]
        for i in range(len(poly))
    ]


@dataclass
class SolveRecord:
    theta: Point
    result: object
    primal_value: float
    plane_upper: Plane
    max_bound_violation: float
    max_equality_residual: float
    stationarity_residual: float
    dual_sign_violation: float


class ParametricFBA:
    def __init__(self) -> None:
        self.model = cobra.io.load_json_model(str(MODEL_PATH))
        self.reactions = list(self.model.reactions)
        self.ids = [r.id for r in self.reactions]
        self.index = {rid: i for i, rid in enumerate(self.ids)}
        required = ["EX_glc__D_e", "EX_o2_e", "BIOMASS_Ec_iJO1366_core_53p95M",
                    "PGI", "G6PDH2r"]
        missing = [x for x in required if x not in self.index]
        if missing:
            raise ValueError("Missing required reactions: " + ", ".join(missing))
        self.S = create_stoichiometric_matrix(
            self.model, array_type="lil").tocsr()
        self.n = len(self.reactions)
        self.objective = np.asarray(
            [float(r.objective_coefficient) for r in self.reactions])
        if np.count_nonzero(self.objective) != 1:
            raise ValueError("Expected a single primary biomass objective reaction")
        self.lb_const_f = [frac(float(r.lower_bound)) for r in self.reactions]
        self.ub_f = [frac(float(r.upper_bound)) for r in self.reactions]
        self.lb_glc_f = [Fraction(0)] * self.n
        self.lb_o2_f = [Fraction(0)] * self.n
        self.lb_const_f[self.index["EX_glc__D_e"]] = Fraction(0)
        self.lb_const_f[self.index["EX_o2_e"]] = Fraction(0)
        self.lb_glc_f[self.index["EX_glc__D_e"]] = Fraction(-1)
        self.lb_o2_f[self.index["EX_o2_e"]] = Fraction(-1)
        self.lb_const = np.asarray([float(x) for x in self.lb_const_f])
        self.lb_glc = np.asarray([float(x) for x in self.lb_glc_f])
        self.lb_o2 = np.asarray([float(x) for x in self.lb_o2_f])
        self.ub = np.asarray([float(x) for x in self.ub_f])
        self.b0_f = [Fraction(0)] * self.S.shape[0]
        self.bg_f = [Fraction(0)] * self.S.shape[0]
        self.bo_f = [Fraction(0)] * self.S.shape[0]
        self.b0 = np.zeros(self.S.shape[0])
        self.bg = np.zeros(self.S.shape[0])
        self.bo = np.zeros(self.S.shape[0])
        self.projection = [self.index["PGI"], self.index["G6PDH2r"]]
        self.face_A = sp.vstack(
            [self.S, sp.csr_matrix(self.objective.reshape(1, -1))], format="csr")
        self._S_exact_columns = self._exact_fraction_columns(self.S)
        self._face_exact_columns = self._exact_fraction_columns(self.face_A)
        self.face_b0_f = self.b0_f + [Fraction(0)]
        self.face_bg_f = self.bg_f + [Fraction(0)]
        self.face_bo_f = self.bo_f + [Fraction(0)]
        self.options = {
            "presolve": True,
            "primal_feasibility_tolerance": 1e-10,
            "dual_feasibility_tolerance": 1e-10,
        }
        self.domain = [
            (Q_GLC[0], Q_O2[0]),
            (Q_GLC[1], Q_O2[0]),
            (Q_GLC[1], Q_O2[1]),
            (Q_GLC[0], Q_O2[1]),
        ]
        self.max_abs_bound_f = self._max_abs_bounds_over_domain()
        self.primary_cache: dict[Point, SolveRecord] = {}
        self.support_cache: dict[tuple[Point, Plane, tuple[float, float]], SolveRecord] = {}

    @staticmethod
    def _exact_fraction_columns(matrix: sp.csr_matrix) -> list[list[tuple[int, Fraction]]]:
        csc = matrix.tocsc()
        return [
            [(int(csc.indices[k]), frac(float(csc.data[k])))
             for k in range(int(csc.indptr[j]), int(csc.indptr[j + 1]))]
            for j in range(csc.shape[1])
        ]

    def _max_abs_bounds_over_domain(self) -> list[Fraction]:
        out = []
        for j in range(self.n):
            vals = [abs(self.lb_const_f[j] + qg * self.lb_glc_f[j]
                        + qo * self.lb_o2_f[j]) for qg, qo in self.domain]
            vals.append(abs(self.ub_f[j]))
            out.append(max(vals))
        return out

    def bounds_at(self, theta: Point) -> tuple[np.ndarray, list[tuple[float, float]]]:
        qg, qo = theta
        lb_f = [self.lb_const_f[j] + qg * self.lb_glc_f[j]
                + qo * self.lb_o2_f[j] for j in range(self.n)]
        lb = np.asarray([float(x) for x in lb_f])
        return lb, list(zip(lb, self.ub))

    def dual_upper_plane(self, res, c_min: np.ndarray, A_eq: sp.csr_matrix,
                         b0_f: list[Fraction], bg_f: list[Fraction],
                         bo_f: list[Fraction]) -> Plane:
        """Exact residual-corrected upper plane for the associated max LP.

        `res` is a SciPy/HiGHS minimization of -max_objective. For the
        minimization dual, lower-bound marginals must be nonnegative and
        upper-bound marginals nonpositive. They are projected onto those sign
        cones, then the exact rational stationarity residual is bounded by
        sum_j |r_j| max_domain |x_j|. This gives a valid lower Lagrangian
        plane for the LP with the binary-float data and hence a valid upper
        plane for the associated maximization problem.
        """
        y = [frac(float(v)) for v in np.asarray(res.eqlin.marginals)]
        lo_raw = [frac(float(v)) for v in np.asarray(res.lower.marginals)]
        up_raw = [frac(float(v)) for v in np.asarray(res.upper.marginals)]
        # A feasible box-dual sign convention for SciPy/HiGHS marginals.
        lo = [max(value, Fraction(0)) for value in lo_raw]
        up = [min(value, Fraction(0)) for value in up_raw]
        c = [frac(float(v)) for v in c_min]
        exact_columns = (self._S_exact_columns if A_eq.shape == self.S.shape
                         else self._face_exact_columns)
        base = sum((b0_f[i] * y[i] for i in range(len(y))), Fraction(0))
        base += sum((self.lb_const_f[j] * lo[j] + self.ub_f[j] * up[j]
                     for j in range(self.n)), Fraction(0))
        ag = sum((bg_f[i] * y[i] for i in range(len(y))), Fraction(0))
        ag += sum((self.lb_glc_f[j] * lo[j] for j in range(self.n)), Fraction(0))
        ao = sum((bo_f[i] * y[i] for i in range(len(y))), Fraction(0))
        ao += sum((self.lb_o2_f[j] * lo[j] for j in range(self.n)), Fraction(0))
        resid_corr = Fraction(0)
        for j in range(self.n):
            aty = sum((coefficient * y[row]
                       for row, coefficient in exact_columns[j]), Fraction(0))
            residual = c[j] - aty - lo[j] - up[j]
            resid_corr += abs(residual) * self.max_abs_bound_f[j]
        lower_plane = (base - resid_corr, ag, ao)
        return tuple(-x for x in lower_plane)  # type: ignore[return-value]

    def _quality(self, res, c_min: np.ndarray, A_eq: sp.csr_matrix,
                 b_eq: np.ndarray, lb: np.ndarray) -> tuple[float, float, float, float]:
        x = np.asarray(res.x)
        bound_violation = max(
            float(np.max(np.maximum(lb - x, 0.0), initial=0.0)),
            float(np.max(np.maximum(x - self.ub, 0.0), initial=0.0)),
        )
        eq_res = float(np.max(np.abs(A_eq @ x - b_eq), initial=0.0))
        y = np.asarray(res.eqlin.marginals)
        low = np.asarray(res.lower.marginals)
        high = np.asarray(res.upper.marginals)
        stationarity = np.asarray(c_min - A_eq.T @ y - low - high).ravel()
        stationarity_res = float(np.max(np.abs(stationarity), initial=0.0))
        sign_violation = max(
            float(np.max(np.maximum(-low, 0.0), initial=0.0)),
            float(np.max(np.maximum(high, 0.0), initial=0.0)),
        )
        return bound_violation, eq_res, stationarity_res, sign_violation

    def solve_primary(self, theta: Point) -> SolveRecord:
        if theta in self.primary_cache:
            return self.primary_cache[theta]
        lb, bounds = self.bounds_at(theta)
        res = linprog(-self.objective, A_eq=self.S, b_eq=self.b0,
                      bounds=bounds, method="highs", options=self.options)
        if not res.success:
            raise RuntimeError(f"Primary LP failed at {theta}: {res.message}")
        plane = self.dual_upper_plane(
            res, -self.objective, self.S, self.b0_f, self.bg_f, self.bo_f)
        quality = self._quality(res, -self.objective, self.S, self.b0, lb)
        record = SolveRecord(theta, res, float(self.objective @ res.x), plane,
                             *quality)
        self.primary_cache[theta] = record
        return record

    def support_rhs(self, phi: Plane) -> tuple[list[Fraction], list[Fraction], list[Fraction]]:
        return (self.face_b0_f[:-1] + [phi[0]],
                self.face_bg_f[:-1] + [phi[1]],
                self.face_bo_f[:-1] + [phi[2]])

    def solve_support(self, theta: Point, phi: Plane,
                      direction: tuple[float, float]) -> SolveRecord:
        key = (theta, phi, direction)
        if key in self.support_cache:
            return self.support_cache[key]
        lb, bounds = self.bounds_at(theta)
        b0_f, bg_f, bo_f = self.support_rhs(phi)
        b_eq_f = [b0_f[i] + theta[0] * bg_f[i] + theta[1] * bo_f[i]
                  for i in range(len(b0_f))]
        b_eq = np.asarray([float(v) for v in b_eq_f])
        objective = np.zeros(self.n)
        objective[self.projection[0]] = direction[0]
        objective[self.projection[1]] = direction[1]
        c_min = -objective
        res = linprog(c_min, A_eq=self.face_A, b_eq=b_eq, bounds=bounds,
                      method="highs", options=self.options)
        if not res.success:
            # Degenerate primary-face pins can trigger a false infeasibility
            # in presolve for an otherwise feasible support LP. Retry with
            # presolve disabled and slightly looser feasibility tolerances;
            # residuals are still recorded and checked against the declared
            # primal threshold below.
            retries = [
                ("highs", {"presolve": False,
                           "primal_feasibility_tolerance": 1e-8,
                           "dual_feasibility_tolerance": 1e-9}),
                ("highs-ds", {"presolve": False,
                               "primal_feasibility_tolerance": 1e-8,
                               "dual_feasibility_tolerance": 1e-9}),
            ]
            failures = [res.message]
            for retry_method, retry_options in retries:
                retry = linprog(c_min, A_eq=self.face_A, b_eq=b_eq,
                                bounds=bounds, method=retry_method,
                                options=retry_options)
                if retry.success:
                    res = retry
                    break
                failures.append(retry.message)
            else:
                raise RuntimeError(
                    f"Support LP failed at {theta} for {direction}: {failures}")
        plane = self.dual_upper_plane(
            res, c_min, self.face_A, b0_f, bg_f, bo_f)
        quality = self._quality(res, c_min, self.face_A, b_eq, lb)
        record = SolveRecord(theta, res,
                             float(objective @ res.x), plane, *quality)
        self.support_cache[key] = record
        return record


def float_convex_hull(points: list[tuple[float, float]],
                       duplicate_tol: float = 1e-9) -> list[tuple[float, float]]:
    """Monotone-chain hull with explicit near-duplicate/collinearity tolerances."""
    ordered = sorted(points)
    unique: list[tuple[float, float]] = []
    for point in ordered:
        if not unique or math.hypot(point[0] - unique[-1][0],
                                    point[1] - unique[-1][1]) > duplicate_tol:
            unique.append(point)
    if len(unique) <= 2:
        return unique
    span = max(
        max(p[0] for p in unique) - min(p[0] for p in unique),
        max(p[1] for p in unique) - min(p[1] for p in unique),
        1.0,
    )
    cross_tol = 1e-12 * span * span

    def cross(o, a, b):
        return ((a[0] - o[0]) * (b[1] - o[1])
                - (a[1] - o[1]) * (b[0] - o[0]))

    lower: list[tuple[float, float]] = []
    for point in unique:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= cross_tol:
            lower.pop()
        lower.append(point)
    upper: list[tuple[float, float]] = []
    for point in reversed(unique):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= cross_tol:
            upper.pop()
        upper.append(point)
    hull = lower[:-1] + upper[:-1]
    return hull if hull else [unique[0]]


def pointwise_projected_fan(
    solver: ParametricFBA,
    theta: Point,
    phi: Plane,
    tolerance: float = SUPPORT_GAP_TOL,
    max_iterations: int = 80,
) -> dict[str, object]:
    """Recover and support-certify one 2D projected set at a fixed environment.

    This support-oracle convex-hull routine handles polygon, segment, and
    singleton projections separately. It is pointwise; it does not by itself
    certify the environmental fan between the supplied parameter values.
    """
    directions: list[tuple[float, float]] = [
        (1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0),
    ]
    seen_directions: list[tuple[float, float]] = []
    certificates: list[dict[str, object]] = []
    for iteration in range(1, max_iterations + 1):
        points: list[tuple[float, float]] = []
        direction_records: dict[tuple[float, float], SolveRecord] = {}
        for d in directions:
            if any(math.hypot(d[0] - old[0], d[1] - old[1]) < 1e-10
                   for old in seen_directions):
                continue
            record = solver.solve_support(theta, phi, d)
            seen_directions.append(d)
            direction_records[d] = record
            points.append((float(record.result.x[solver.projection[0]]),
                           float(record.result.x[solver.projection[1]])))
        # Include all prior support witnesses so refinement never loses a hull point.
        for d in seen_directions:
            record = solver.support_cache[(theta, phi, d)]
            points.append((float(record.result.x[solver.projection[0]]),
                           float(record.result.x[solver.projection[1]])))
        hull = float_convex_hull(points)
        if not hull:
            raise RuntimeError("Support oracle returned no projected witness")

        if len(hull) >= 3:
            tests = []
            for i, p in enumerate(hull):
                q = hull[(i + 1) % len(hull)]
                dx, dy = q[0] - p[0], q[1] - p[1]
                norm = math.hypot(dx, dy)
                if norm > 0:
                    tests.append((dy / norm, -dx / norm))
        elif len(hull) == 2:
            dx, dy = hull[1][0] - hull[0][0], hull[1][1] - hull[0][1]
            norm = math.hypot(dx, dy)
            if norm <= 0:
                tests = [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)]
            else:
                tangent = (dx / norm, dy / norm)
                normal = (-tangent[1], tangent[0])
                tests = [tangent, (-tangent[0], -tangent[1]),
                         normal, (-normal[0], -normal[1])]
        else:
            tests = [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)]

        new_directions: list[tuple[float, float]] = []
        iteration_certs = []
        unresolved = []
        for d in tests:
            record = solver.solve_support(theta, phi, d)
            hull_support = max(d[0] * p[0] + d[1] * p[1] for p in hull)
            upper = float(plane_value(record.plane_upper, theta))
            primal = float(record.primal_value)
            dual_excess = upper - hull_support
            primal_excess = primal - hull_support
            iteration_certs.append({
                "direction": list(d),
                "hull_support": hull_support,
                "primal_support_witness": primal,
                "dual_upper_bound": upper,
                "dual_excess_over_hull": dual_excess,
                "max_primal_dual_gap": upper - primal,
                "max_equality_residual": record.max_equality_residual,
                "max_bound_violation": record.max_bound_violation,
            })
            if primal_excess > tolerance:
                new_point = (float(record.result.x[solver.projection[0]]),
                             float(record.result.x[solver.projection[1]]))
                if all(math.hypot(new_point[0] - p[0], new_point[1] - p[1])
                       > 1e-9 for p in hull):
                    new_directions.append(d)
                else:
                    unresolved.append({"direction": list(d),
                                       "reason": "primal support excess but no distinct point"})
            elif dual_excess > tolerance:
                unresolved.append({"direction": list(d),
                                   "reason": "dual upper bound remains outside hull tolerance"})
        certificates = iteration_certs
        if new_directions:
            directions = new_directions
            continue
        if unresolved:
            raise RuntimeError(
                f"Pointwise projected hull remains uncertified at {theta}: {unresolved[:3]}")
        # Use dual width bounds to classify near-degenerate hulls at the
        # declared projection tolerance rather than trusting a floating hull's
        # raw affine dimension.
        numeric_dim = "polygon" if len(hull) >= 3 else "segment" if len(hull) == 2 else "singleton"
        edge_directions = [c["direction"] for c in certificates]
        if len(hull) >= 2:
            pairs = [(math.hypot(hull[j][0] - hull[i][0],
                                 hull[j][1] - hull[i][1]), hull[i], hull[j])
                     for i in range(len(hull)) for j in range(i + 1, len(hull))]
            diameter, p0, p1 = max(pairs, key=lambda row: row[0])
            tangent = unit_direction((p1[0] - p0[0], p1[1] - p0[1]))
            normal = (-tangent[1], tangent[0])
        else:
            diameter = 0.0
            tangent = (1.0, 0.0)
            normal = (0.0, 1.0)

        def support_upper(direction: tuple[float, float]) -> tuple[float, dict[str, object]]:
            record = solver.solve_support(theta, phi, direction)
            upper = float(plane_value(record.plane_upper, theta))
            certificate = {
                "direction": list(direction),
                "hull_support": max(direction[0] * p[0] + direction[1] * p[1]
                                    for p in hull),
                "primal_support_witness": record.primal_value,
                "dual_upper_bound": upper,
                "max_primal_dual_gap": upper - record.primal_value,
                "max_equality_residual": record.max_equality_residual,
                "max_bound_violation": record.max_bound_violation,
                "probe_type": "dimension-classification-width-bound",
            }
            return upper, certificate

        dim_certs = []
        x_plus, cert = support_upper((1.0, 0.0)); dim_certs.append(cert)
        x_minus, cert = support_upper((-1.0, 0.0)); dim_certs.append(cert)
        y_plus, cert = support_upper((0.0, 1.0)); dim_certs.append(cert)
        y_minus, cert = support_upper((0.0, -1.0)); dim_certs.append(cert)
        coordinate_width_upper = [max(0.0, x_plus + x_minus),
                                  max(0.0, y_plus + y_minus)]
        if len(hull) >= 2:
            n_plus, cert = support_upper(normal); dim_certs.append(cert)
            n_minus, cert = support_upper((-normal[0], -normal[1])); dim_certs.append(cert)
            normal_width_upper = max(0.0, n_plus + n_minus)
        else:
            normal_width_upper = 0.0
        certificates.extend(dim_certs)

        if max(coordinate_width_upper) <= PROJECTED_DIMENSION_TOL:
            dim = "singleton_at_declared_tolerance"
            normal_edges = []
            endpoint_directions = []
        elif len(hull) >= 2 and normal_width_upper <= PROJECTED_DIMENSION_TOL:
            dim = "segment_at_declared_tolerance"
            normal_edges = [list(normal), [-normal[0], -normal[1]]]
            endpoint_directions = [list(tangent), [-tangent[0], -tangent[1]]]
        else:
            dim = "polygon"
            normal_edges = edge_directions
            endpoint_directions = []

        return {
            "theta": [float(theta[0]), float(theta[1])],
            "phi_pin_exact_binary_fraction": plane_to_json(phi),
            "numeric_hull_dimension": numeric_dim,
            "dimension_at_tolerance": dim,
            "dimension_tolerance": PROJECTED_DIMENSION_TOL,
            "hull_vertices_ccw": [list(p) for p in hull],
            "coordinate_width_upper_bounds": coordinate_width_upper,
            "estimated_hull_diameter": diameter,
            "normal_width_upper_bound_for_long_axis": normal_width_upper,
            "normal_fan_edge_directions": normal_edges,
            "endpoint_support_directions": endpoint_directions,
            "iterations": iteration,
            "support_direction_certificates": certificates,
            "n_support_directions_queried": len(seen_directions),
        }
    raise RuntimeError(f"Pointwise hull refinement cap reached at {theta}")


def frac_polygon_area(poly: list[Point]) -> float:
    return abs(float(polygon_area2(poly))) / 2.0


def triangulate_convex(poly: list[Point]) -> list[list[Point]]:
    if len(poly) < 3:
        return []
    return [[poly[0], poly[i], poly[i + 1]]
            for i in range(1, len(poly) - 1)
            if polygon_area2([poly[0], poly[i], poly[i + 1]]) != 0]


def resolve_envelope(
    solver: ParametricFBA,
    domain: list[Point],
    kind: str,
    phi: Plane | None = None,
    direction: tuple[float, float] | None = None,
    tolerance: float = SUPPORT_GAP_TOL,
    max_iterations: int = MAX_ENVELOPE_ITERATIONS,
) -> dict[str, object]:
    """Enumerate lower-envelope cells and certify each by primal witnesses.

    Each discovered dual plane is a conservative affine upper bound for the
    binary-float LP data, corrected in exact Fraction arithmetic. The lower
    envelope is refined until its gap to solver primal witnesses is within
    tolerance at every vertex of every cell; convex interpolation then gives
    a tolerance-level lower witness throughout each cell, without extrapolating
    a parameter grid. The primal witnesses remain floating-point and are not an
    exact-rational feasibility proof.
    """
    if kind not in {"primary", "support"}:
        raise ValueError(kind)
    if kind == "support" and (phi is None or direction is None):
        raise ValueError("Support envelope needs a primary pin and readout direction")

    def solve(point: Point) -> SolveRecord:
        return (solver.solve_primary(point) if kind == "primary"
                else solver.solve_support(point, phi, direction))

    planes: list[Plane] = []
    for point in domain:
        record = solve(point)
        add_distinct_plane(planes, record.plane_upper, domain)
    cell_records: list[dict[str, object]] = []
    total_lp_calls_start = len(solver.primary_cache) if kind == "primary" else len(solver.support_cache)

    for iteration in range(1, max_iterations + 1):
        cells = lower_envelope_cells(domain, planes)
        if not cells:
            raise RuntimeError(f"No lower-envelope cells for {kind} {direction}")
        added_any = False
        failed: list[tuple[Point, float]] = []
        staged: list[dict[str, object]] = []
        for cell in cells:
            pidx = int(cell["plane_index"])
            upper_plane = planes[pidx]
            poly = cell["polygon"]
            records = [solve(point) for point in poly]
            gaps = [float(plane_value(upper_plane, point)) - rec.primal_value
                    for point, rec in zip(poly, records)]
            if min(gaps) < -tolerance:
                raise RuntimeError(
                    f"Dual upper plane below primal at {kind}/{direction}: {min(gaps)}")
            max_gap = max(gaps)
            if max_gap > tolerance:
                # Add all useful dual planes at vertices where the current
                # upper envelope is not tight enough.
                for point, rec, gap in zip(poly, records, gaps):
                    if gap > tolerance * 0.25:
                        if add_distinct_plane(planes, rec.plane_upper, domain):
                            added_any = True
                if not added_any:
                    failed.extend((point, gap) for point, gap in zip(poly, gaps)
                                  if gap > tolerance)
            values = [rec.primal_value for rec in records]
            # A fan triangulation lets primal solutions at all polygon vertices
            # be convexly interpolated, preserving feasibility and affine RHS.
            triangle_planes: list[Plane] = []
            witness_triangles: list[dict[str, object]] = []
            plane_fit_error = 0.0
            if len(poly) >= 3:
                for triangle in triangulate_convex(poly):
                    tri_values = [records[poly.index(point)].primal_value
                                  for point in triangle]
                    local_plane = affine_plane_through(triangle, tri_values)
                    triangle_planes.append(local_plane)
                    witness_triangles.append({
                        "polygon": triangle,
                        "primal_witness_plane": local_plane,
                    })
                    for point, value in zip(triangle, tri_values):
                        plane_fit_error = max(
                            plane_fit_error,
                            abs(float(plane_value(local_plane, point)) - value))
            residuals_ok = all(
                rec.max_bound_violation <= PRIMAL_RESIDUAL_TOL
                and rec.max_equality_residual <= PRIMAL_RESIDUAL_TOL
                for rec in records)
            staged.append({
                "polygon": poly,
                "dual_upper_plane": upper_plane,
                "primal_values_at_vertices": values,
                "primal_witness_planes_on_triangulation": triangle_planes,
                "primal_witness_triangles": witness_triangles,
                "max_primal_dual_gap": max_gap,
                "max_primal_residual": max(
                    max(rec.max_bound_violation, rec.max_equality_residual)
                    for rec in records),
                "max_plane_fit_error": plane_fit_error,
                "residuals_pass": residuals_ok,
            })
        if failed and not added_any:
            raise RuntimeError(f"No new dual planes but gap failures: {failed[:3]}")
        if added_any:
            continue
        # At this point the lower-envelope cells cover the domain and every
        # cell has a primal lower witness within the chosen dual gap tolerance.
        cell_records = staged
        break
    else:
        raise RuntimeError(f"Envelope iteration cap reached for {kind}/{direction}")

    if any(not row["residuals_pass"] for row in cell_records):
        raise RuntimeError(f"Primal residual threshold failed for {kind}/{direction}")
    area2 = sum((abs(polygon_area2(row["polygon"])) for row in cell_records),
                Fraction(0))
    target_area2 = abs(polygon_area2(domain))
    if area2 != target_area2:
        raise RuntimeError(
            f"Envelope cells cover exact doubled area {area2}, expected {target_area2}")
    total_lp_calls_end = len(solver.primary_cache) if kind == "primary" else len(solver.support_cache)
    return {
        "kind": kind,
        "direction": list(direction) if direction is not None else None,
        "phi_pin": plane_to_json(phi) if phi is not None else None,
        "iterations": iteration,
        "n_dual_planes": len(planes),
        "n_cells": len(cell_records),
        "cell_area_sum": float(area2 / 2),
        "cell_area_sum_exact_fraction": str(area2 / 2),
        "domain_area": float(target_area2 / 2),
        "domain_area_exact_fraction": str(target_area2 / 2),
        "lp_calls_added": total_lp_calls_end - total_lp_calls_start,
        "cells": cell_records,
    }


def polygon_intersection_area(poly1: list[Point], poly2: list[Point]) -> list[Point]:
    return intersect_polygons(poly1, poly2)


def overlay_partitions(base_poly: list[Point], partitions: list[list[dict[str, object]]]) -> list[dict[str, object]]:
    common: list[dict[str, object]] = [{"polygon": base_poly, "indices": []}]
    for part in partitions:
        next_common: list[dict[str, object]] = []
        for current in common:
            for i, cell in enumerate(part):
                overlap = polygon_intersection_area(current["polygon"], cell["polygon"])
                if len(overlap) >= 3 and polygon_area2(overlap) != 0:
                    next_common.append({"polygon": overlap,
                                        "indices": current["indices"] + [i]})
        common = next_common
    return common


def unit_direction(direction: tuple[float, float]) -> tuple[float, float]:
    norm = math.hypot(direction[0], direction[1])
    if norm == 0:
        raise ValueError("A support direction must be nonzero")
    return direction[0] / norm, direction[1] / norm


def serialize_cell_certificate(cell: dict[str, object]) -> dict[str, object]:
    return {
        "cell_is_closed_and_includes_boundary": True,
        "environment_polygon": polygon_to_json(cell["polygon"]),
        "environment_polygon_exact_fraction": polygon_to_exact_json(cell["polygon"]),
        "dual_upper_plane_exact_binary_fraction": plane_to_json(cell["dual_upper_plane"]),
        "primal_witness_triangles": [
            {
                "environment_triangle_exact_fraction": polygon_to_exact_json(
                    row["polygon"]),
                "primal_witness_plane_exact_binary_fraction": plane_to_json(
                    row["primal_witness_plane"]),
            } for row in cell["primal_witness_triangles"]
        ],
        "max_primal_dual_gap": cell["max_primal_dual_gap"],
        "max_primal_residual": cell["max_primal_residual"],
        "max_plane_fit_error": cell["max_plane_fit_error"],
        "residuals_pass": cell["residuals_pass"],
    }


def main() -> None:
    t0 = time.time()
    if not MODEL_PATH.is_file() or not PLAN_PATH.is_file():
        raise FileNotFoundError("Model or frozen projected-fan plan missing")
    solver = ParametricFBA()
    primary = resolve_envelope(
        solver, solver.domain, "primary", tolerance=PRIMARY_GAP_TOL)
    primary_triangles: list[dict[str, object]] = []
    for ci, cell in enumerate(primary["cells"]):
        for tri in triangulate_convex(cell["polygon"]):
            records = [solver.solve_primary(point) for point in tri]
            values = [record.primal_value for record in records]
            phi = affine_plane_through(tri, values)
            upper_plane = cell["dual_upper_plane"]
            gaps = [float(plane_value(upper_plane, point) - value)
                    for point, value in zip(tri, values)]
            if max(gaps) > PRIMARY_GAP_TOL:
                raise RuntimeError(
                    f"Primary triangle {ci} has gap {max(gaps)} > tolerance")
            primary_triangles.append({
                "primary_cell_index": ci,
                "polygon": tri,
                "phi_pin": phi,
                "primary_dual_upper_plane": upper_plane,
                "primary_gap_at_vertices": gaps,
                "primary_vertex_objectives": values,
            })

    # These directions provide an informative outer support description and
    # initialize the pointwise hull oracle. They are not assumed to exhaust the
    # projected fan: every pointwise hull is adaptively refined independently.
    direction_map = {
        "pgi_max": (1.0, 0.0),
        "pgi_min": (-1.0, 0.0),
        "g6pdh2r_max": (0.0, 1.0),
        "g6pdh2r_min": (0.0, -1.0),
        "sum_max": unit_direction((1.0, 1.0)),
        "sum_min": unit_direction((-1.0, -1.0)),
        "difference_max": unit_direction((1.0, -1.0)),
        "difference_min": unit_direction((-1.0, 1.0)),
        "edge_normal_m3_m8": unit_direction((-3.0, -8.0)),
        "edge_normal_12_7": unit_direction((12.0, 7.0)),
        "edge_normal_12_17": unit_direction((12.0, 17.0)),
        "edge_normal_m3_2": unit_direction((-3.0, 2.0)),
    }

    support_envelopes: list[dict[str, object]] = []
    candidate_cells: list[dict[str, object]] = []
    pointwise_hulls: list[dict[str, object]] = []
    pointwise_failures: list[dict[str, object]] = []
    support_area_pass_by_triangle: dict[int, bool] = {}
    pointwise_dimension_counts = {
        "polygon": 0,
        "segment_at_declared_tolerance": 0,
        "singleton_at_declared_tolerance": 0,
    }

    for ti, primary_tri in enumerate(primary_triangles):
        domain = primary_tri["polygon"]
        phi = primary_tri["phi_pin"]
        resolved: dict[str, dict[str, object]] = {}
        for name, direction in direction_map.items():
            result = resolve_envelope(
                solver, domain, "support", phi=phi, direction=direction,
                tolerance=SUPPORT_GAP_TOL)
            resolved[name] = result
            support_envelopes.append({
                "primary_triangle_index": ti,
                "support_name": name,
                **{key: value for key, value in result.items() if key != "cells"},
                "cells": [serialize_cell_certificate(cell)
                          for cell in result["cells"]],
            })

        common = overlay_partitions(
            domain, [resolved[name]["cells"] for name in direction_map])
        common_area2 = sum((abs(polygon_area2(cell["polygon"]))
                            for cell in common), Fraction(0))
        triangle_area2 = abs(polygon_area2(domain))
        support_area_pass_by_triangle[ti] = common_area2 == triangle_area2
        if common_area2 != triangle_area2:
            raise RuntimeError(
                f"Candidate support cells fail exact coverage for primary triangle {ti}")

        parameter_vertices = sorted({point for cell in common
                                     for point in cell["polygon"]})
        for ci, common_cell in enumerate(common):
            indices = common_cell["indices"]
            selected = [resolved[name]["cells"][indices[k]]
                        for k, name in enumerate(direction_map)]
            candidate_cells.append({
                "primary_triangle_index": ti,
                "candidate_cell_index_within_triangle": ci,
                "cell_is_closed_and_includes_boundary": True,
                "environment_polygon": polygon_to_json(common_cell["polygon"]),
                "environment_polygon_exact_fraction": polygon_to_exact_json(
                    common_cell["polygon"]),
                "environment_boundary_edges_exact_fraction": polygon_edges_to_exact_json(
                    common_cell["polygon"]),
                "support_cell_indices": indices,
                "candidate_support_halfplanes": [
                    {
                        "support_name": name,
                        "direction": list(direction_map[name]),
                        "dual_upper_plane_exact_binary_fraction": plane_to_json(
                            selected[k]["dual_upper_plane"]),
                        "max_primal_dual_gap": selected[k]["max_primal_dual_gap"],
                    } for k, name in enumerate(direction_map)
                ],
            })

        # This is an adaptive pointwise audit on vertices of the candidate
        # support partition, NOT a proof that the hull fan is constant in each
        # two-dimensional environmental interior.
        for theta in parameter_vertices:
            try:
                hull = pointwise_projected_fan(
                    solver, theta, phi, tolerance=SUPPORT_GAP_TOL)
                hull["primary_triangle_index"] = ti
                hull["environment_point_exact_fraction"] = [str(x) for x in theta]
                pointwise_hulls.append(hull)
                pointwise_dimension_counts[hull["dimension_at_tolerance"]] += 1
            except Exception as exc:
                pointwise_failures.append({
                    "primary_triangle_index": ti,
                    "environment_point_exact_fraction": [str(x) for x in theta],
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                })

    primary_area2 = sum((abs(polygon_area2(cell["polygon"]))
                         for cell in primary["cells"]), Fraction(0))
    primary_area = float(primary_area2 / 2)
    triangle_area2s = [abs(polygon_area2(row["polygon"]))
                       for row in primary_triangles]
    primary_cover_pass = (
        primary_area2 == Fraction(136)
        and sum(triangle_area2s, Fraction(0)) == primary_area2
    )
    support_cover_pass = all(support_area_pass_by_triangle.values())
    overall_status = "INCOMPLETE_PROJECTED_NORMAL_FAN_ADAPTIVE_SUPPORT_PROBES_ONLY"
    max_support_gap = max(
        float(cell["max_primal_dual_gap"])
        for envelope in support_envelopes for cell in envelope["cells"]
    )
    out = {
        "review_date": "2026-12-07",
        "status": overall_status,
        "model_id": solver.model.id,
        "model_path": "data/bigg_models/iJO1366.json",
        "model_sha256": sha256(MODEL_PATH),
        "model_reactions": len(solver.reactions),
        "environmental_domain": {
            "q_glc": [float(Q_GLC[0]), float(Q_GLC[1])],
            "q_o2": [float(Q_O2[0]), float(Q_O2[1])],
            "other_bounds": "unchanged from model JSON",
            "area": 68.0,
            "area_exact_fraction": "68",
        },
        "optimal_set": {
            "definition": "Primary biomass face before pFBA/final tie-break, numerically pinned on each primary triangle by the affine interpolation of solver primal objective values.",
            "objective_reaction": "BIOMASS_Ec_iJO1366_core_53p95M",
            "not_the_growth_and_parsimony_face": True,
            "not_the_tolerance_banded_lexicographic_face": True,
            "exact_rational_primary_face_certified": False,
        },
        "projection": {
            "reaction_coordinates": ["PGI", "G6PDH2r"],
            "ambient_dimension": 2,
            "projection_shape": "polygon, segment, or singleton-at-declared-tolerance; classified pointwise at adaptive candidate-support-cell vertices, not throughout cell interiors",
            "candidate_support_directions": {
                name: list(direction) for name, direction in direction_map.items()
            },
            "full_normal_fan_certified": False,
            "reason_not_complete": "The finite candidate support directions and the adaptive pointwise hulls at environmental-cell vertices do not rule out a new exposed vertex or normal-cone regime in the interior of an environmental cell. No outer-polygon vertex-attainment proof over every cell interior was completed.",
        },
        "tolerances": {
            "primary_primal_dual_gap": PRIMARY_GAP_TOL,
            "support_primal_dual_gap": SUPPORT_GAP_TOL,
            "primal_bound_and_equality_residual": PRIMAL_RESIDUAL_TOL,
            "pointwise_projected_hull_duplicate_tolerance": 1e-9,
            "pointwise_projected_hull_orientation_tolerance": 1e-12,
            "pointwise_projection_dimension_width_upper": PROJECTED_DIMENSION_TOL,
            "highs_primal_feasibility_tolerance": solver.options["primal_feasibility_tolerance"],
            "highs_dual_feasibility_tolerance": solver.options["dual_feasibility_tolerance"],
            "dual_upper_bound_arithmetic": "exact Fraction arithmetic on the binary-float LP data and HiGHS duals, with exact stationarity residual correction",
        },
        "coverage": {
            "primary_value_envelope_cells": primary["n_cells"],
            "primary_value_envelope_area_exact_fraction": str(primary_area2 / 2),
            "primary_triangle_count": len(primary_triangles),
            "candidate_support_direction_count": len(direction_map),
            "candidate_environmental_support_cells": len(candidate_cells),
            "pointwise_hull_probe_count": len(pointwise_hulls),
            "pointwise_hull_failure_count": len(pointwise_failures),
            "pointwise_projection_dimension_counts": pointwise_dimension_counts,
            "primary_rectangle_cover_pass_exact_area": primary_cover_pass,
            "candidate_support_partition_cover_pass_exact_area": support_cover_pass,
            "max_candidate_support_primal_dual_gap": max_support_gap,
            "full_environmental_normal_fan_complete": False,
        },
        "primary_cells": [
            {
                "cell_is_closed_and_includes_boundary": True,
                "environment_polygon": polygon_to_json(cell["polygon"]),
                "environment_polygon_exact_fraction": polygon_to_exact_json(
                    cell["polygon"]),
                "dual_upper_plane_exact_binary_fraction": plane_to_json(
                    cell["dual_upper_plane"]),
                "max_primal_dual_gap": cell["max_primal_dual_gap"],
                "max_primal_residual": cell["max_primal_residual"],
                "residuals_pass": cell["residuals_pass"],
            } for cell in primary["cells"]
        ],
        "primary_triangles": [
            {
                "primary_cell_index": row["primary_cell_index"],
                "environment_triangle": polygon_to_json(row["polygon"]),
                "environment_triangle_exact_fraction": polygon_to_exact_json(
                    row["polygon"]),
                "solver_primal_value_plane_exact_binary_fraction": plane_to_json(
                    row["phi_pin"]),
                "stage1_dual_upper_plane_exact_binary_fraction": plane_to_json(
                    row["primary_dual_upper_plane"]),
                "stage1_gap_at_vertices": row["primary_gap_at_vertices"],
            } for row in primary_triangles
        ],
        "support_direction_envelopes": support_envelopes,
        "candidate_environmental_support_cells": candidate_cells,
        "pointwise_projected_hulls_at_candidate_cell_vertices": pointwise_hulls,
        "pointwise_hull_failures": pointwise_failures,
        "limitations": [
            "This artifact is deliberately incomplete: candidate support directions and pointwise hull probes do not establish the full environmental fan.",
            "The exact primary-optimal face is not rationally certified; stage-1 values and primal witnesses are floating-point, although corrected dual upper bounds use exact Fraction arithmetic on the binary-float LP representation.",
            "The full normal fan must still be closed over environmental cell interiors, including any interior-only projected vertices and all dimension-transition boundaries.",
            "This is only the (PGI,G6PDH2r) projection; it is not the full 2,583-reaction-space normal fan.",
        ],
        "runtime_seconds": time.time() - t0,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n",
                        encoding="utf-8")
    print(json.dumps({
        "status": out["status"],
        "primary_cells": len(out["primary_cells"]),
        "primary_triangles": len(primary_triangles),
        "candidate_support_directions": len(direction_map),
        "candidate_support_cells": len(candidate_cells),
        "pointwise_hull_probes": len(pointwise_hulls),
        "pointwise_hull_failures": len(pointwise_failures),
        "coverage": out["coverage"],
        "runtime_seconds": out["runtime_seconds"],
        "output": str(OUT_PATH),
    }, indent=2))

if __name__ == "__main__":
    main()
