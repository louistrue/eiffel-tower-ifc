"""Class and material decisions. An unfamiliar source role must stop the build."""
import csv
from pathlib import Path
from step import schema
from functools import lru_cache
from ifcopenshell.util.type import get_applicable_types

parents={
 'Bearing':'Bearing.USERDEFINED','Anchor':'ElementAssembly.ACCESSORY_ASSEMBLY',
 'Chord':'Member.CHORD','Face':'ElementAssembly.USERDEFINED','Splice':'ElementAssembly.ACCESSORY_ASSEMBLY',
 'Lattice':'ElementAssembly.TRUSS','Crossing':'ElementAssembly.ACCESSORY_ASSEMBLY',
 'Cabin':'ElementAssembly.USERDEFINED','Bogie':'ElementAssembly.USERDEFINED',
 'Chair':'Furniture.CHAIR','Table':'Furniture.TABLE','Rail':'Railing.BALUSTRADE',
 'Tree':'GeographicElement.VEGETATION','Flight':'StairFlight.STRAIGHT',
 'Lift':'TransportElement.ELEVATOR','Arch':'ElementAssembly.ARCH','Panel':'ElementAssembly.BRACED_FRAME',
 'Foundation':'ElementAssembly.SUPPORTINGASSEMBLY','Pump':'Pump.USERDEFINED',
 'Assembly':'ElementAssembly.USERDEFINED','Door':'Door.DOOR'}
@lru_cache(None)
def check(code):
    cls,pre=code.split('.')
    typ=cls+'Type'
    assert typ in get_applicable_types(cls,'IFC4X3'),cls
    attr=next(a for a in schema.declaration_by_name(typ).all_attributes() if a.name()=='PredefinedType')
    assert pre in attr.type_of_attribute().declared_type().enumeration_items(),code
    return cls,typ,pre

catalog={}
for row in csv.DictReader(Path(__file__).with_name('catalog.tsv').open(),delimiter='\t'):
    k=row['Layer'],row['Role']
    assert k not in catalog,k
    catalog[k]=check(row['Class.PredefinedType']),row['Material hypothesis']
for code in parents.values():check('Ifc'+code)

def source(layer,zone):
    if layer=='Fasteners' and ('Sabot' in zone or 'Bearing' in zone):return 'Plate VI'
    if layer=='Arches':return 'Plate VII'
    if layer=='Iron' and zone.endswith((' 01',' 02',' 03',' 04')):return 'Lower lattice'
    if layer=='Summit':return 'Summit study'
    if layer in ('Transport','Drives'):return 'Lift study'
    return layer
