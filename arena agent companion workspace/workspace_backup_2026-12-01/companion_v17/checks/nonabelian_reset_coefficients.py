"""Regression check: ordered second-order expansion of four matrix factors."""
import numpy as np
from scipy.linalg import norm
rng=np.random.default_rng(19)
M,N,P,Q,M2,N2,P2,Q2=[rng.normal(size=(3,3)) for _ in range(8)]
I=np.eye(3)
C1=N+Q+M-P
C2=N2+Q2+M2+P@P-P2+N@Q+N@M-N@P+Q@M-Q@P-M@P
for e in [.04,.02,.01,.005]:
 um=I+e*M+e*e*M2; up=I+e*N+e*e*N2
 gp=I+e*P+e*e*P2; gq=I+e*Q+e*e*Q2
 h=up@gq@um@np.linalg.inv(gp)
 err=norm(h-I-e*C1-e*e*C2)
 print(f'eps={e:.3g} third-order scaled error={err/e**3:.6g}')
 assert err < 100*e**3
