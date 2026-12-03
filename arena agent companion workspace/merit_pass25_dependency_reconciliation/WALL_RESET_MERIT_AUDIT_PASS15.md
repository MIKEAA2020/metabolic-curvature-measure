# Wall matching and reset merit examination — pass 15

## Reconciliation and adjudication

The earlier wall audit correctly distinguished matched frame transitions from independent physical resets, and documented source-level sign, crossing-detection and polygon-refinement issues in historical simulations. Those corrections remain in place. The matched-wall quadratic theorem uses its own tangential matching and regularity hypotheses; it does not validate the historical reset experiments or supply general stratified descent.

The previous nonabelian reset expansion, however, unnecessarily assumed that the common limiting reset equals the identity in the physical frame. A general nonidentity limit is not merely a cosmetic case: it conjugates the minus-side transport, changing the ordered coefficients. This pass resolves that missing dependency rather than discarding the physical-reset program.

## Result strengthened

The ordered second-order reset proposition now permits any common invertible limiting reset G. It normalizes the two reset expansions on the right by G inverse and conjugates the minus-side transport by G. Multiplying in the original physical order yields the full first- and second-order coefficients; setting G=I recovers the previous formula.

The first-order coefficient vanishes exactly when the specified reset holonomy is I+O(epsilon^2). Such cancellation along one chosen loop does not imply tangential matching. A counterexample has zero side connections and a nonconstant wall reset, but crossing points chosen so their reset matrices coincide. The proposition does not compute the coefficients of any historical or physical application.

## Verification and limitations

- `checks/nonidentity_reset_pass15.py` checks the expanded coefficients with exact noncommuting 2x2 matrices and a nonidentity G; output: `nonidentity_reset_checks_pass15.txt`.
- Re-ran the previous identity-reset, matched nonabelian-wall, matched/reset and U(1) defect checks; output: `wall_prior_regression_pass15.txt`. These test declared models, not the entire historical simulation battery.
- Structural reconciliation retains all 37 historical anchors and reports no missing/duplicate local labels or absent figures. The main PDF compiled successfully in two final passes, 93 pages; supplement remains 15 pages. No searched unresolved-reference/citation, duplicate-label, overfull or oversized-float warnings appeared.

The source of physical reset and connection coefficients, arbitrary stratified gluing, and full reproduction of the historical wall simulations remain open. This is a targeted pass, not a completed whole-manuscript audit.
