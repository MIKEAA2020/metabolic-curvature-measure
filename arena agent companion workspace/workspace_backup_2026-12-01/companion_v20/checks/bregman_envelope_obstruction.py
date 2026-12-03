"""High-precision check for the Bregman-budget/envelope obstruction."""
import mpmath as m
m.mp.dps=80
psi=lambda t:m.log(1+m.exp(t))
r=lambda p:psi(p*p)**2
p0=m.mpf(1);a=4*psi(1)/(1+m.exp(-1));b=m.mpf(2)
print('surrogate derivative Dr(F)',m.nstr(a,30),'base kappa_B',0,'K_E with Vmax=1',m.nstr(a,30))
for se in ['0.1','0.05','0.02','0.01','0.005']:
 e=m.mpf(se);dp=e**2
 loss=(r(p0+dp)-r(p0))**2/(2*b)
 ratio=loss/e**4;expected=a**2/(2*b)
 print('epsilon',se,'relative Bregman loss',m.nstr(loss,16),'loss/epsilon^4',m.nstr(ratio,16),'expected limit',m.nstr(expected,16))
 assert abs(ratio/expected-1)<m.mpf('0.03')
assert m.diff(lambda p:b-(r(p)-r(p0))**2/2,p0)==0
print('base curvature sensitivity zero; quartic law verified numerically for the explicitly specified smooth surrogate')
