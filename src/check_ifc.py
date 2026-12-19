import sys,collections
import ifcopenshell as ifc,ifcopenshell.validate
for filename in sys.argv[1:]:
    f=ifc.open(filename)
    log=ifc.validate.json_logger()
    ifc.validate.validate(f,log,express_rules=True)
    print(filename,len(log.statements),collections.Counter(x.get('attribute') for x in log.statements).most_common(8),flush=True)
    if log.statements:
        for x in log.statements[:3]:print(x['message'][:280],str(x.get('instance'))[:140])
        sys.exit(1)
