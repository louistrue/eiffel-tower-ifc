"""Publish the exchange requirements and evaluate them on the complete tower."""
from ifctester import ids
import ifcopenshell
import csv
doc=ids.Ids(title='Eiffel | Component information',description='Full tower, IFC4.3 ADD2. Counts and type relationships checked separately.')
def rule(cls):
    spec=ids.Specification(name='Identify '+cls,ifcVersion=['IFC4X3_ADD2'],minOccurs=1)
    spec.applicability.append(ids.Entity(name=cls.upper()))
    spec.requirements.extend([ids.Attribute(name='Name'),ids.Attribute(name='Tag')])
    doc.specifications.append(spec)
    return spec
for cls in sorted(set(row['Class'] for row in csv.DictReader(open('classes.tsv'),delimiter='\t'))):
    rule(cls)
    t=rule(cls+'Type')
    t.requirements.append(ids.Attribute(name='PredefinedType'))
    t.requirements.append(ids.Property(propertySet='Eiffel_HistoricalEvidence',baseName='EvidenceStatus',value='Interpretive reconstruction',dataType='IFCLABEL'))
assert doc.to_xml('Eiffel.ids')
doc=ids.open('Eiffel.ids',validate=True)
f=ifcopenshell.open('Eiffel.ifc')
doc.validate(f,should_filter_version=True)
for s in doc.specifications:
    print(s.name,len(s.applicable_entities),s.status,flush=True)
    assert s.status and s.applicable_entities,s.name
