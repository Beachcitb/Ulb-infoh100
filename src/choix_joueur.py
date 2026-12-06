import ui
import gestion_plantes
import create_map #juste tempo pour les test
import manage_bat #pour les test aussi
import gestion_plantes
"""note générale de conception : si des valeurs invalides sont rentrer elle seront ignorée ou stopperont l'action du joueur, comme ca il peut arreter l'action si il a fait une fausse manip,donc j'utilise des for loop et non des while"""
def action_selectionner(choix:str,ferme:list,nb_or:int,nb_puits:int,nb_réservoir_eau:int,nb_marché_fermier:int,nb_puits_amélioré:int,nb_réservoir_eau_amélioré:int,nb_marché_fermier_amélioré:int,nb_energie:int,nb_aubergine,nb_courgette,nb_chou,plantes:dict,plantes_vie:dict,nb_eau:int,nb_robot:int):
    """performe une fonction spécifique en fonction du choix du joueur"""
    code = 2   # 0 fin de partie , 1 fin de tour , 2 continue
    match choix:
        case "f":
            code = 0
        case "b":
            ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot = améliorer_batiment(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
        case "m":
            ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot = choix_achat(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
        case "a":
            ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot = selection_action(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
        case "s":
            code = 1
        case _:
            print("La valeur entrée n'est pas valide")
            return action_selectionner(ui.afficher_action(),ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
    return code,ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    
def selection_action(Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    """choix entre planter , arroser , cultiver, miner"""
    print("Choisissez entre: 'a' pour arroser,'p' pour planter,'c' pour cultiver ,'m' pour miner  \n")
    choix = input("Entrez votre choix : ")
    match choix:
        case "a":
            plantes,plantes_vie,nb_eau,nb_energie = arroser(plantes,plantes_vie,nb_eau,nb_energie)
        case "p":
            Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie = planter(Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie)
        case "c":
            plantes,plantes_vie,nb_energie,nb_or = cultiver(plantes,plantes_vie,nb_energie,nb_or)
        case "m":
            nb_energie,nb_or,Map = miner(nb_energie,nb_or,Map)
        case _:
            print("Le choix n'est pas valide.")
            return selection_action(Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
    return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    
def position_x_y(Map:list):
    hauteur = len(Map) #y
    longueur = len(Map[0]) #x
    correcte=False #permet de lancer la vérification
    """fonction qui permet de choisir une position x et y sur la map"""
    while correcte != True:
        try :
            x = int(input("Donnez la position du x : "))
            y = int(input("Donnez la position du y : "))
            if  x < longueur and x >=0 and y < hauteur and y >=0 :
                correcte = True
            else:
                print("Les valeurs entrées ne sont pas valides")
        except:
            print("Les valeurs entrées ne sont pas valides")
            correcte = False
    return x,y

    
def planter(Map:list,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes:dict,plantes_vie:dict):
    """plante les plantes,retourne un dic avec les postions , leurs durée de vie et la lettre correspondante a leurs identifications"""
    print("Choisissez le nombre et le type de plante à planter (planter coute 1 énergie)")
    choix = input( "'a' aubergine ,'c' courgette , 'h' chou : ")
    nb = -1
    pos = []
    height = len(Map)
    length = len(Map[0])
    while nb < 0 or not(isinstance(nb,int)):
        try :
            nb = int(input("Entrez le nombre de plante(s) a planter: "))
        except:
            print("La valeur n'est pas valide")
    if nb > nb_energie:
        print("Vous n'avez pas assez d'énergie pour faire cela")
        return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
    match choix:
        case "a":
            if nb > nb_aubergine :
                print("vous n'avez pas assez d'aubergine")
                return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            print("Entrez les positions selon les valeurs x et y des postions où planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if choix_x >= length or choix_x < 0  or choix_y >= height or choix_y < 0 or (choix_x,choix_y) in plantes or (choix_x,choix_y) in pos or Map[choix_y][choix_x] != "." :
                        print("Valeur impossible, elle sera ignorée. Il y a déjà quelque chose de placé ici.")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                        nb_energie -= 1
                        nb_aubergine -=1
                except:
                     print("Vous avez entrer de mauvaise valeur. Veuillez refaire l'étape.")
                     return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "a"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case "c":
            if nb > nb_courgette :
                print("vous n'avez pas assez de courgette")
                return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            print("Entrez les positions selon les valeurs x et y des postions ou planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if  choix_x >= length or choix_x < 0  or choix_y >= height or choix_y < 0 or (choix_x,choix_y) in plantes or (choix_x,choix_y) in pos or Map[choix_y][choix_x] != "." :
                        print("La valeur est impossible, elle sera ignorée. Il y a déjà quelque chose de placé ici.")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                        nb_energie -= 1
                        nb_courgette -=1
                except:
                    print("Vous avez entrer de mauvaise valeur, veuillez refaire l'étape.")
                    return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "c"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case "h":
            if nb > nb_chou :
                print("vous n'avez pas assez de chou")
                return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            print("Entrez les positions selon les valeurs x et y des postions ou planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if choix_x >= length or choix_x < 0  or choix_y >= height or choix_y < 0 or (choix_x,choix_y) in plantes or (choix_x,choix_y) in pos or Map[choix_y][choix_x] != "." :
                        print("La valeur est impossible , elle sera ignorée. Il y a déjà quelque chose de placé ici")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                        nb_energie -= 1
                        nb_chou -=1
                except:
                    print("Vous avez entré une mauvaise valeur, veuiller refaire l'étape.")
                    return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "h"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case _:
            print("choix invalide")
            return Map, nb_energie, nb_aubergine, nb_courgette, nb_chou, plantes, plantes_vie
    return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie
#planter(create_map.create_map(),10,2,0,0,[()],[()],{},[()],{})               essai
    
def arroser(plantes:dict,plantes_vie:dict,nb_eau,nb_energie):
    """remet la valeur de arrose a False"""
    nb_plante = -1
    while nb_plante < 0 or not(isinstance(nb_plante,int)):
        try :
            nb_plante = int(input("Entrez le nombre de plante a arroser :"))
        except :
            print("valeur invalide")
    if nb_plante > nb_eau or nb_plante > nb_energie:
        print("Vous n'avez pas assez d'eau ou d'énergie")
        return plantes,plantes_vie,nb_eau,nb_energie
    for i in range(nb_plante):
        try :
            x = int(input("entrer la valeur x : "))
            y = int(input("entrer la valeur y : "))
            if (x,y) in plantes.keys():
                #on peut arroser une plante deja arroser
                arrose,nb_tour,cultivable = plantes_vie[(x,y)]
                plantes_vie[(x,y)] = (False,nb_tour,cultivable)
                nb_eau -= 1
                nb_energie -= 1
            else:
                print("Ce n'est pas une plante")
        except :
            print("La valeur n'est pas valide , elle sera ignorée")
    return plantes,plantes_vie,nb_eau,nb_energie

def cultiver(plantes:dict,plantes_vie:dict,nb_energie,nb_or):
    """gagne l'or de la plante et la retire du dictionnaire ,on peut cultiver une plante qui n'est pas mur mais on la retire juste"""
    nb = -1
    while nb < 0 or not(isinstance(nb,int)):
        try:
            nb= int(input("Entrez le nombre de plante a cultiver : "))
        except:
            print("La valeur est invalide")
    if nb > nb_energie :
        print("Vous n'avez pas assez d'énergie")
        return plantes,plantes_vie,nb_energie,nb_or
    for i in range(nb):
        try : 
            x = int(input("Entrez la valeur x pour la plante a cultiver" ))
            y = int(input("Entrez la valeur y pour la plante a cultiver" ))
            if (x,y) in plantes.keys():
                tipe = plantes[(x,y)] 
                arrose,tour,cultivable = plantes_vie[(x,y)]
                if tipe == "a" and cultivable:
                    nb_or += 4
                elif tipe == "h" and cultivable:
                    nb_or += 5
                elif tipe == "c" and cultivable:
                    nb_or += 3
                plantes_vie.pop((x,y))
                plantes.pop((x,y))
        except :
            print("La valeur n'est pas valide , elle sera ignorée")
            nb -= 1
    nb_energie -= nb
    return plantes,plantes_vie,nb_energie,nb_or
                    
def miner(nb_energie,nb_or,Map:list):
    """au lieu de devoir avoir un outil on va juste mettre que miner coute trois d'énergie"""
    nb = -1
    length = len(Map[0])
    height = len(Map)
    while nb < 0 or not(isinstance(nb,int)):
        try :
            nb = int(input("Entrez le nombre d'or / de baie à miner :"))
        except :
            print("La valeur n'est pas valide")
    if nb*3 > nb_energie:
        print("Vous n'avez pas assez d'energie")
        return nb_energie,nb_or,Map
    for i in range(nb):
        try :
            x = int(input("Entrer la valeur x : "))
            y = int(input("Entrer la valeur y : "))
            if x in range(length) and y in range(height):
                if Map[y][x] == "\033[33m#\033[0m":
                    nb_or += 1
                    Map[y][x] = "."
                elif Map[y][x] == "\033[32m@\033[0m":
                    nb_energie += 4
                    Map[y][x] = "."
                elif Map[y][x] == "\033[95m§\033[0m":
                    nb_energie += 20
                    nb_or += 10
                    Map[y][x] = "."
                else:
                    print("Vous ne pouvez pas miner a cet endroit")
                    nb -= 1
        except :
            print("La valeur n'est pas valide")
            nb -= 1
    return nb_energie - nb*3,nb_or,Map

def choix_achat(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    """choix entre achat batiment ,robot, plante """
    choix=input('Que voulez vous acquérir? Entrez "b" pour un bâtiment. Entrez "r" pour un robot. Entrez "p" pour une plante\nchoix: ')
    while choix != "b" and choix != "r" and choix != "p":
        print("La valeur est invalide")
        choix=input('Que voulez vous aquérir? Entrez "b" pour un batiment. Entrez "r" pour un robot. Entrez "p" pour une plante')
    if choix == "p":
        ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot= achat_plante(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
    if choix =="b":
        ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot=achat_batiment(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
    if choix=="r":
        ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot=achat_robot(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
    return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        
def achat_robot(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    """Fonction qui définit le changement de variable du à l'achat d'un robot (1 robot = 2or)"""
    correcte = False #Utiliser pour vérifier que la valeur entrée est correcte
    while correcte != True:
        try :
            nb=int(input("Combien de robot(s) voudriez vous acheter?\n choix: "))
            if nb <= 0:
                print("La valeur n'est pas valide")
                correcte = False
            else :
                correcte = True
        except:
            print("La valeur n'est pas valide")
            correcte = False
    if nb*2 > nb_or :
        print("Vous n'avez pas assez de pièce d'or pour acheter ce nombre de robot")
        return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    else:
        nb_or=nb_or-nb*2
        nb_robot=nb_robot+nb
        return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        
        
    
def achat_puits(nb_or:int,nb_puits:int):
    """Une des trois fonction utiliser dans achat_batiment qui s'occupe de vérifier si l'on a les ressources pour acheter un puits et change les variables associé à l'achat"""
    if manage_bat.puits(nb_or,nb_puits)[0] == "oui":
        construction="oui"
        nb_or=manage_bat.puits(nb_or,nb_puits)[1]
        nb_puits=manage_bat.puits(nb_or,nb_puits)[2]
        return construction,nb_or,nb_puits
    else:
        construction="non"
        return construction,nb_or,nb_puits

def achat_réservoir_eau(nb_or:int,nb_réservoir_eau:int):
    """Une des trois fonction utiliser dans achat_batiment qui s'occupe de vérifier si l'on a les ressources pour acheter un réservoir d'eau et change les variables associé à l'achat"""
    if manage_bat.réservoir_eau(nb_or,nb_réservoir_eau)[0] == "oui":
        construction="oui"
        nb_or=manage_bat.réservoir_eau(nb_or,nb_réservoir_eau)[1]
        nb_réservoir_eau=manage_bat.réservoir_eau(nb_or,nb_réservoir_eau)[2]
        return construction,nb_or,nb_réservoir_eau
    else:
        construction="non"
        return construction,nb_or,nb_réservoir_eau

def achat_marché_fermier(nb_or:int,nb_marché_fermier:int):
    """Une des trois fonction utiliser dans achat_batiment qui s'occupe de vérifier si l'on a les ressources pour acheter un marché_fermier et change les variables associé à l'achat"""
    if manage_bat.marché_fermier(nb_or,nb_marché_fermier)[0] == "oui":
        construction="oui"
        nb_or=manage_bat.marché_fermier(nb_or,nb_marché_fermier)[1]
        nb_marché_fermier=manage_bat.marché_fermier(nb_or,nb_marché_fermier)[2]
        return construction,nb_or,nb_marché_fermier
    else:
        construction="non"
        return construction,nb_or,nb_marché_fermier
    

def achat_batiment(Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    """fonction qui permet de acheter et placer les bâtiments"""
    texte = "Quelle bâtiment voudriez-vous construire?\npuits (cout : 1or / effet : +1 eau par tour) : appuyer sur (p)\nréservoir_eau (cout : 2or / effet : lors de l'événement 'pluie' vous obtenez la moitié de l'eau apporter par la pluie en plus )  : appuyer sur (r)\nmarché_fermier (cout : 5or / effet : +1or par tour ) : appuyer sur (m)\nchoix:"
    bat = input(texte)
    while bat not in ("p","r","m"):
        print("La valeur entrée n'est pas valide")
        bat = input(texte)
    x,y = position_x_y(Map)
    if Map[y][x] != "." or (x,y) in plantes:
        print("Il y a déjà quelque chose ici, vous ne pouvez pas construire le bâtiment")
    else:
        if bat == "p":
            construction,nb_or,nb_puits = achat_puits(nb_or,nb_puits)
        elif bat == "r":
            construction,nb_or,nb_réservoir_eau = achat_réservoir_eau(nb_or,nb_réservoir_eau)
        else:
            construction,nb_or,nb_marché_fermier = achat_marché_fermier(nb_or,nb_marché_fermier)
        if construction == "oui":
            Map[y][x] = bat
    return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        

    return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot  
def améliorer_batiment(Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    if nb_réservoir_eau==0 and nb_puits==0 and nb_marché_fermier==0:
        print( "Vous n'avez aucun bâtiment à améliorer")
    else:
        choix=input("Que voulez vous améliorer?\npuits (cout : 1 nb_or / effet : +6 nb_eau par tour) : appuyez sur (p)\nréservoir_eau (cout : 2 nb_or / effet : +10 nb_eau pour l'événement pluie) : appuyez sur (r)\nmarché_fermier (cout :4 nb_or / effet : +1 nb_or par tour) : appuyez sur (m)\nchoix: ")
        while choix != "p" and choix != "r" and choix != "m":
            print("La valeur entrée n'est pas valide")
            choix=input("Que voulez vous améliorer?\npuits (cout : 1 nb_or / effet : +6 nb_eau par tour) : appuyez sur (p)\nréservoir_eau (cout : 2 nb_or / effet : +10 nb_eau pour l'événement pluie) : appuyez sur (r)\nmarché_fermier (cout :4 nb_or / effet : +1 nb_or par tour) : appuyez sur (m)\nchoix: ")
        if choix=="p":
            print("Indiquez sur la map quel bâtiment vous voudriez améliorer: ")
            x,y=position_x_y(Map)
            if Map[y][x]==choix:
                nb_or,nb_puits_amélioré=manage_bat.améliorer(nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,choix)
                Map[y][x] ="P"
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            else :
                print("Sur cette case, il n'y a pas de bâtiment qui peuvent être amélioré")
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        if choix=="r":
            print("Indiquez sur la map quel bâtiment vous voudriez améliorer: ")
            x,y=position_x_y(Map)
            if Map[y][x]==choix:
                nb_or,nb_réservoir_eau_amélioré=manage_bat.améliorer(nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,choix)
                Map[y][x] ="R"
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            else:
                print("Sur cette case il n'y a pas de bâtiment qui peuvent être amélioré")
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        if choix=="m":
            print("Indiquez sur la map quel bâtiment vous voudriez améliorer: ")
            x,y=position_x_y(Map)
            if Map[y][x]==choix:
                nb_or,nb_marché_fermier_amélioré=manage_bat.améliorer(nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,choix)
                Map[y][x] ="M"
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            else:
                print("Sur cette case il n'y a pas de bâtiment qui peuvent être amélioré")
                return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    return Map,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
                    
def achat_plante(ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot):
    """propose différent type de plante avec différente propriété"""
    print("Choisissez la plante à acheter:  \n -courgette :  \"c \" , 1 Or d'achat ,arroser tous les 2 tours ,+3 or à la fin, cultivé au 5 éme tour \n -choux:  \" h \"  2 Or d'achat, arroser tous les tours, +5 or à la fin, cultivé  après 3 tours  \n -aubergine : \" a \"  3 Or d'achat, pas d'eau nécéssaire , +4 Or à la fin, cultivé après 5 tours  \n -haricot magique , effet inconnu,lettre de selection inconnu,100 or   \n")
    
    choix = input("Faites votre choix : ")
    try :
        nb = int(input("Nombre à acheter : "))
    except:
        print("Vous avez manqué de respect au gérant du magasin, il n'a pas aimer et vous a virer")
        return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    if nb <= 0 :
        print("Il est temps de se reposer")
        return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
    match choix :
        case "c":
            if nb_or < nb:
                print("Vous ne possédez pas les fonds nécessaires, le gérant du magasin s'est énervé et vous a viré")
                return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            nb_or -= nb
            print(" or restant :",nb_or)
            nb_courgette += nb
            return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        case "a":
            if nb_or < nb*3:
                print("Vous ne possédez pas les fonds , dégagez.")
                return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            nb_or -= nb*3
            print(" or restant :",nb_or)
            nb_aubergine += nb
            return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        case "h":
            if nb_or < nb*2:
                print("Plein d'espoirs mais toujours pauvre, au revoir")
                return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            nb_or -= nb*2
            print(" or restant :",nb_or)
            nb_chou += nb
            return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        case "j":
            if nb_or < 100:
                print("Vous avez trouvé la lettre mais vous ne possédez pas les fonds")
                return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
            print("Bravo, vous avez acquis l'haricot magique ! Après avoir planter l'haricot et attendu le lendemain rien ne se passe . Vous décidez donc d'attendre 2 semaines, une pousse ridicule mais normal de haricot pousse, vous avez été arnaqué. En colère vous détruisez la pousse.")
            return ferme,nb_or-100,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        case _:
            print("On n'a pas ce que vous demandez, revenez plus tard ")
            return ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot
        

        

