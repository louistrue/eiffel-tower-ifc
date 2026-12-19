"""Rewrite repository links for the self-contained offline edition."""
from pathlib import Path
repo=Path(__file__).resolve().parent.parent
if not (repo/'SEMANTICS.md').exists():repo=Path('../..').resolve()
docs=repo/'docs'
out=Path('Delivery')
notes=(docs/'MODEL.md').read_text().replace('(REVIEW.md)','(Checks/review.md)').replace('(../checks/verification.txt)','(Checks/verification.txt)').replace('(../SEMANTICS.md)','(SEMANTICS.md)')
(out/'README.md').write_text(notes)
s=(repo/'SEMANTICS.md').read_text().replace('(checks/','(Checks/').replace('(docs/REVIEW.md)','(Checks/review.md)').replace('(https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/Bearing.ifc)','(Details/Bearing.ifc)')
for name in ['verify.py','src/']:
    s=s.replace(']('+name,'](https://github.com/louistrue/eiffel-tower-ifc/blob/v2.0.0/'+name)
(out/'SEMANTICS.md').write_text(s)
