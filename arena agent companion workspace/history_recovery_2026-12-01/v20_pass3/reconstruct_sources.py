"""Reconstruct v20 pass-3 sources from v19 and final v20; verify recorded hashes."""
from pathlib import Path
import hashlib
home = Path('/home/user')
out = Path(__file__).parent
old = (home/'companion_v19/companion_categorical_v19.tex').read_text()
s = (home/'companion_v20/companion_categorical_v20.tex').read_text()
a = old.index('\\begin{remark}[A pinned-network intervention with distinct observables]')
b = old.index('\\begin{remark}[A precise bridge, not semantic unification]', a)
s = s.replace('Illustrative L1, wall, finite-envelope, RAF-channel, seven-map and simplicial', 'Illustrative L1, wall, finite-envelope, seven-map and simplicial', 1)
s = s.replace('\\begin{remark}[A selected model, not semantic unification]', old[a:b]+'\\begin{remark}[A precise bridge, not semantic unification]', 1)
t = (home/'companion_v20/illustrative_supplement.tex').read_text()
a = t.index('\\section{A pinned-network pruning and channel calculation}')
b = t.index('\\end{document}', a)
t = t[:a-1] + t[b:]
for name, value, expected in [
    ('companion_categorical_v20.tex', s, 'b4f635df46221f32d498895b62ac81328209abaaf900964428b5d828cc9dab99'),
    ('illustrative_supplement.tex', t, '5f30807fce3875c85fdb42b20a5fa9be4b969dc4161231b2d0f7bc837f8305ca')]:
    data=value.encode(); assert hashlib.sha256(data).hexdigest()==expected
    (out/name).write_bytes(data)
    print(name, expected, 'MATCH')
