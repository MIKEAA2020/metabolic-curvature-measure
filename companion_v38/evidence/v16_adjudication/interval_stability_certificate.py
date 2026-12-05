"""Extend interval root script with interval Cholesky Lyapunov certificates."""
from pathlib import Path
p=Path(__file__).resolve().parent
source=(p/'interval_equilibrium_certificate.py').read_text()
source=source.replace('import json,numpy as np,mpmath as mp','import json,numpy as np,mpmath as mp\nfrom scipy.linalg import solve_continuous_lyapunov')
inject='''
  # Symmetric positive P solving A.T P + P A = -I approximately.
  A=matrix
  Pmat=solve_continuous_lyapunov(A.T, -np.eye(nf));Pmat=(Pmat+Pmat.T)/2
  PM=[[point(Pmat[i,j]) for j in range(nf)] for i in range(nf)]
  H=[[ -sum((PM[k][i]*J[free[k]][j] + J[free[k]][i]*PM[k][j] for k in range(nf)),point(0)) for j in range(nf)] for i in range(nf)]
  # Interval LDL^T with no pivoting, each diagonal enclosure strictly positive.
  def ldl_cert(M):
   n=len(M);U=[[point(0) for j in range(n)] for i in range(n)];dd=[]
   for i in range(n):
    d=M[i][i]-sum((U[i][k]*U[i][k]*dd[k] for k in range(i)),point(0))
    if not d.a>point(0):return False,i,d
    dd.append(d);U[i][i]=point(1)
    for j in range(i+1,n):
     U[j][i]=(M[j][i]-sum((U[j][k]*U[i][k]*dd[k] for k in range(i)),point(0)))/d
   return True,n,min(float(v.a) for v in dd)
  pcert=ldl_cert(PM);hcert=ldl_cert(H)
  print(name,'LYAPUNOV','P_LDL',pcert,'H_LDL',hcert,flush=True)
'''
source=source.replace('  success=True;break',inject+'\n  success=True;break')
exec(compile(source,'interval_lyapunov_expanded.py','exec'),{'__file__':str(p/'interval_equilibrium_certificate.py'),'__name__':'__main__'})
