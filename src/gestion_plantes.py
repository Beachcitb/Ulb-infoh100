"""gére le moment ou il faut arroser , revendre la plante"""
import create_map
def affichage_plantes(plantes:dict,plantes_vie:dict,Map:list):
  """si elle doivent etre arroser alors couleur jaune, si cultivable alors couleurs rouge"""
  for i in plantes_vie.keys():
    arroser,tour,cutivable = plantes_vie[i]
    if arroser == True:
      x,y = i
      Map[x][y] == "\033[33m" + plantes[i] + "\033[0m"
    elif cutivable == True:
      x,y = i
      Map[x][y] == "\033[31m" + plantes[i] + "\033[0m"
    else:
      x,y = i
      Map[y][x] == plantes[i] 
    create_map.afficher_map(Map)
affichage_plantes({(2,2):"a"},{(2,2):(False,0,False)},create_map.create_map())
