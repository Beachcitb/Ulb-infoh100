"""gére le moment ou il faut arroser , revendre la plante"""
import create_map
def affichage_plantes(plantes:dict,plantes_vie:dict,Map:list):
  """si elle doivent etre arroser alors couleur jaune, si cultivable alors couleurs rouge"""
  for i in plantes_vie.keys():
    arroser,tour,cutivable = plantes_vie[i]
    if arroser == True:
      x,y = i
      Map[y][x] = "\033[33m" + plantes[i] + "\033[0m"
    elif cutivable == True:
      x,y = i
      Map[y][x] = "\033[31m" + plantes[i] + "\033[0m"
    else:
      x,y = i
      Map[y][x] = plantes[i] 
  return Map
def update_plantes(plantes:dict,plantes_vie:dict,Map:list,plante_morte):
    """met a jour le nombre de tour de la plante et vérifie si elle a été arroser , cultiver et met a jour sa situation"""
    """cette fonctions doit etre appeler en fin de tour"""
    for i in list(plantes.keys()):
        x,y = i
        tipe = plantes[i]
        arrose,nb_tour,cultiver = plantes_vie[i]
        if tipe == "a":
            #cette plante ne doit pas etre arroser
            if cultiver and nb_tour >= 5:
                Map[y][x] = "."
                plante_morte += 1
                plantes.pop(i)
                plantes_vie.pop(i)#elle n'a pas été cultiver et pourri
            elif nb_tour == 4:
                plantes_vie[i] = tuple((False,5,True))
            else :
                plantes_vie[i] = tuple((False,nb_tour+1,False))
        elif tipe == "c":
            if cultiver and nb_tour >= 5:
                Map[y][x] = "."
                plantes.pop(i)
                plantes_vie.pop(i)
                plante_morte += 1
            elif arrose:
                Map[y][x] = "."
                plantes.pop(i)
                plantes_vie.pop(i)
                plante_morte += 1
            elif nb_tour == 4:
                plantes_vie[i] = tuple((False,nb_tour +1,True))#pas besoin de l'arroser quand il faut la cutliver
            elif nb_tour%2 == 0:
                plantes_vie[i] = tuple((True,nb_tour +1,False))
            else:
                plantes_vie[i] = tuple((False,nb_tour+1,False))
        elif tipe == "h":
            if cultiver and nb_tour >=3:
                Map[y][x] = "."
                plantes.pop(i)
                plantes_vie.pop(i)
                plante_morte += 1
            elif arrose:
                Map[y][x] = "."
                plantes.pop(i)
                plantes_vie.pop(i)
                plante_morte += 1
            elif nb_tour == 2:
                plantes_vie[i] = tuple((False,nb_tour+1,True))
            else:
                plantes_vie[i] = tuple((True,nb_tour+1,False))
    return plantes,plantes_vie,plante_morte
