"""Compact index for the one-entity-per-line semantic edition, independent of STEP order."""
import re
from step import schema
classes={d.name().upper():d.name() for d in schema.declarations()}
def index(path):
    catalog={}
    typeids={}
    types={}
    for line in open(path):
        head,_,body=line.partition('=')
        if not head.startswith('#'):continue
        cls,_,args=body.partition('(')
        if cls=='IFCRELDEFINESBYTYPE':
            matches=re.findall(r'#(\d+)',args)
            for i in matches[:-1]:
                assert int(i) not in typeids,i
                typeids[int(i)]=int(matches[-1])
        elif cls.endswith('TYPE'):
            types[int(head[1:])]=re.search(r',\.([A-Z_0-9]+)\.',args)[1]
        elif m:=re.match(r"^'[^']+',\$,'((?:[^']|'')*)',\$,\$,#\d+,#\d+,'([A-Za-z]+)-[0-9a-f]{32}'",args):
            catalog[int(head[1:])]=[m[2],m[1].replace("''","'"),classes[cls]]
    for i,item in catalog.items():
        item.extend([types[typeids[i]],typeids[i]])
    return catalog
