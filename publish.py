"""Assemble offline and GitHub Pages editions from a completed build."""
from pathlib import Path
from shutil import copy2,copytree
import hashlib,zipfile,re
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'build/Delivery')
web=Path('docs')
dist=Path('dist')
dist.mkdir(exist_ok=True)
release='https://github.com/louistrue/eiffel-tower-ifc/releases/download/v2.0.0/'
repo='https://github.com/louistrue/eiffel-tower-ifc/blob/v2.0.0/'
for fname in ['classes.tsv','Eiffel.ids','browser.txt','verification.txt','contacts.tsv','travel.tsv','interfaces.tsv','deep.tsv','disconnected.tsv','duplicates.tsv']:
    copy2(root/'Checks'/fname,Path('checks')/fname)
copy2('checks/geometry.json',root/'Checks')
copytree(root/'Views',web/'Views',dirs_exist_ok=True)
copy2(root/'Elevation.svg',web)
(web/'.nojekyll').touch()
(root/'NOTICE.md').write_text(Path('NOTICE.md').read_text().replace('docs/Sources/','Sources/').replace('docs/MODEL.md','README.md'))
for rel in ('index.html','Explore.html','Details/Press.html'):
    page=(root/rel).read_text()
    if rel.endswith("Explore.html") or rel.endswith("Press.html"):
        page=page.split("<!-- Distribution credits")[0]+"\n<!-- Distribution credits\nhttps://github.com/louistrue/eiffel-tower-ifc/tree/v2.0.0 · MPL-2.0 source · CC BY 4.0 geometry by louistrue\n"+(root/"Sources/Three-LICENSE.txt").read_text()+"\n-->"
        (root/rel).write_text(page)
    for link in re.findall(r'(?:href|src)="([^"]+)"',page.split('<script>')[0]):
        assert (root/rel).parent.joinpath(link).is_file(),link
    page=re.sub(r'href="(?:Layers/|Details/)?([^/"]+\.ifc)"',lambda m:'href="'+release+m[1]+'"',page)
    page=page.replace('href="Layers/', 'href="'+release)
    page=re.sub(r'href="(?:\.\./)?README.md"','href="'+repo+'docs/MODEL.md"',page)
    page=page.replace('href="Checks/review.md"','href="'+repo+'docs/REVIEW.md"')
    page=page.replace('</aside>','<p><a href="'+repo+'NOTICE.md">Credits &amp; licenses</a></p></aside>')
    page=page.replace('</footer>',' <a href="'+repo+'NOTICE.md">Credits &amp; licenses</a></footer>')
    (web/rel).parent.mkdir(exist_ok=True,parents=True)
    (web/rel).write_text(page)
def hashes(files,base):
    return ''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(base))+'\n' for p in sorted(files))
def contents():
    return [p for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS']
(root/'SHA256SUMS').write_text(hashes(contents(),root))
with zipfile.ZipFile(dist/'Eiffel-offline.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
    for p in sorted(contents()+[root/'SHA256SUMS']):
        z.write(p,Path('Eiffel')/p.relative_to(root))
for p in root.rglob('*.ifc'):
    copy2(p,dist/p.name)
copy2(root/'Checks/Eiffel.ids',dist)
copy2(root/'Explore.html',dist)
copy2(root/'Elevation.svg',dist)
(dist/'SHA256SUMS').write_text(hashes([p for p in dist.iterdir() if p.name!='SHA256SUMS'],dist))
