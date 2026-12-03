"""Check the scalar intervention endpoint counterexample."""
import math
threshold=1.; baseline=2.; Tk=math.log(2)/2
x_end=baseline*math.exp(-Tk)
assert x_end>threshold and math.isclose(x_end,math.sqrt(2))
assert all(baseline*math.exp(-Tk*i/1000)>threshold for i in range(1001))
restored=baseline+(x_end-baseline)*math.exp(-1)
delta=abs(restored-baseline)
assert delta < .25
print('baseline',baseline,'threshold',threshold,'knockout endpoint',x_end)
print('minimum knockout value',x_end,'restored at t=1',restored,'distance',delta)
print('endpoint and tolerance pass without a threshold drop; mathematical example only')
