"""Select the moving west carriage in its exact tower coordinates."""
import json
def moving(layer,name):
 if layer=='Transport':
  return name.startswith('Pile 2 ') and name[7:] not in ('Rail incline','Guide','Cable','Traverse','Support rails')
 return name.startswith(('Ouest Longeron','Ouest Galet','Ouest Console de chassis','Ouest Attache de berceau','Ouest Fourche','Ouest Timon','Ouest Chapeau','Ouest Boulon de moyeu','Ouest Essieu','Ouest Plaque','Ouest Ecrou','Ouest Suspension','Ouest Douille'))
if __name__=='__main__':
 for layer in ('Transport','Drives'):
  for row in open(layer+'.jsonl'):
   _,_,name,_,points,_,_=json.loads(row)
   if moving(layer,name):
    assert all(24<z<33 for x,y,z in points),name
    print(row,end='')
