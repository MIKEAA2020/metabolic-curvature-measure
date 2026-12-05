#!/usr/bin/env python3
"""SUPERSEDED - kept for the record.

An early bracket attempt that computed the Lie bracket of the *vertical velocity
fields* in the fibre, giving 1.8444 at (1/4, 1/10) instead of the published
104/225 = 0.4622. The discrepancy is because the correct object is the *base*
bracket of the full horizontal lifts H_i = d/dt_i + a_i(t,y) d/dy, including the
theta-dependence of the coefficients - which is what loop_check.py computes and
which reproduces the manuscript. Use loop_check.py.
"""
print(__doc__)
