"""Select the moving west carriage in its exact tower coordinates."""
def moving(layer,name):
 if layer=='Transport':
  return name.startswith('Pile 2 ') and name[7:] not in ('Rail incline','Guide','Cable','Traverse','Support rails')
 return name.startswith(('Ouest Longeron','Ouest Galet','Ouest Console de chassis','Ouest Attache de berceau','Ouest Fourche','Ouest Timon','Ouest Chapeau','Ouest Boulon de moyeu','Ouest Essieu','Ouest Plaque','Ouest Ecrou','Ouest Suspension','Ouest Douille'))
