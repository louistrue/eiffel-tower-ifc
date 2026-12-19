from parts import generate
from pathlib import Path
import sys
for layer in sys.argv[1:]:
    detail={'Bearing':'Fasteners','Press':'Hydraulics','Brasserie':'Decks'}
    with Path(layer+'.parts').open('w') as out:generate(detail.get(layer,layer),out,layer if layer in detail else False)
