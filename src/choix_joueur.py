import ui
import gestion_plantes
import create_map #juste tempo pour les test
"""note générale de conception : si des valeurs invalides sont rentrer elle seront ignorée ou stopperont l'action du joueur, comme ca il peut arreter l'action si il a fait une fausse manip,donc j'utilise des for loop et non des while"""
def action_selectionner(choix:str):
    """performe une fonction spécifique ex constuire un batiment etc.. en fonction du choix du joueur"""
    """si la fonction retourne 0 cela veut dire que c'est un arret brutal"""
    match choix:
        case "f":#fin de partie
            return 0
        case "$":#achat 
            return 2
        case "b":#batiments
            choix_achat()
            return "batiment"
        case "a":#actions
            selection_action()
            return 2
        case "s":#stop du tour
            return 1
        case _:
            print("valeur entré n'est pas valide")
            action_selectionner(ui.afficher_action())

def selection_action():
    """choix entre planter , arroser , cultiver""" 
    print("faite votre choix : 'a' pour arroser,'p' pour planter,'c' pour cultiver , 'm' pour miner  \n")
    choix = input("faite votre choix : ")
    match choix:
        case "a":
            arroser()
        case "p":
            planter()#maque l'appel des paramètres
        case "c":
            cultiver()
        case "m":
            miner()
        case _:
            print("choix invalide.")
            selection_action()

def planter(Map:list,nb_energie,nb_aubergine,nb_courgette,nb_chou,pos_baie:list,pos_or:list,plantes:dict,pos_bat:list,plantes_vie:dict):
    """plante les plantes,retourne un dic avec les postions , leurs durée de vie et la lettre correspondante a leurs identifications"""
    print("choisissez le nombre de plante a planter (planter coute 1 énergie)")
    choix = input( "'a' aubergine ,'c' courgette , 'h' chou : ")
    nb = -1
    pos = []
    height = len(Map)
    length = len(Map[0])
    while nb < 1 or not(isinstance(nb,int)):
        try :
            nb = int(input("entrez le nombre de plante a planter: "))
        except:
            print("valeur invalide")
    if nb > nb_energie:
        print("vous n'avez pas assez d'énergie")
        return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,pos_baie,pos_or,plantes,plantes_vie
    match choix:
        case "a":
            print("entrez les positions celon les valeurs x et y des postions ou planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if (choix_x,choix_y) in pos or (choix_x,choix_y) in pos_baie or (choix_x,choix_y) in pos_or or (choix_x,choix_y) in pos_bat or choix_x >= length or choix_y >= height or choix_x < 0 or choix_y < 0:#on ne peut pas planter des plantes sur de l'or ou des baies ou des batiments ,mais on peut sur d'autre plantes
                        print("valeur impossible , elle sera ignorée")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                except:
                     print("vous avez entrer de mauvaise valeur , veuiller refaire l'étape.")
                     return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,pos_baie,pos_or,plantes,plantes_vie
            nb_energie -= nb
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "a"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case "c":
            print("entrez les positions celon les valeurs x et y des postions ou planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if (choix_x,choix_y) in pos or (choix_x,choix_y) in pos_baie or (choix_x,choix_y) in pos_or or (choix_x,choix_y) in pos_bat or choix_x >= length or choix_y >= height or choix_x < 0 or choix_y < 0:#on ne peut pas planter des plantes sur de l'or ou des baies ou des batiments ,mais on peut sur d'autre plantes
                        print("valeur impossible , elle sera ignorée")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                except:
                    print("vous avez entrer de mauvaise valeur , veuiller refaire l'étape.")
                    return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,pos_baie,pos_or,plantes,plantes_vie
            nb_energie -= nb
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "c"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case "h":
            print("entrez les positions celon les valeurs x et y des postions ou planter.")
            for i in range(nb):
                try:
                    choix_x = int(input("entrez la valeur en x(int) : "))
                    choix_y = int(input("entrez la valeur en y(int) : "))
                    if (choix_x,choix_y) in pos or (choix_x,choix_y) in pos_baie or (choix_x,choix_y) in pos_or or (choix_x,choix_y) in pos_bat or choix_x >= length or choix_y >= height or choix_x < 0 or choix_y < 0:#on ne peut pas planter des plantes sur de l'or ou des baies ou des batiments ,mais on peut sur d'autre plantes
                        print("valeur impossible , elle sera ignorée")
                        nb -= 1
                    else:
                        pos.append(tuple((choix_x,choix_y)))
                except:
                    print("vous avez entrer de mauvaise valeur , veuiller refaire l'étape.")
                    return Map,nb_energie,nb_aubergine,nb_courgette,nb_chou,pos_baie,pos_or,plantes,plantes_vie
            nb_energie -= nb
            for i in pos:
                """variation des dictionnaires"""
                plantes[i] = "h"
                plantes_vie[i] = tuple((False,0,False))#si il faut l'arrose, le nb de tour qu'elle existe,si il faut la cultiver

        case _:
            print("choix invalide")
            return Map, nb_energie, nb_aubergine, nb_courgette, nb_chou, pos_baie, pos_or, plantes, plantes_vie

planter(create_map.create_map(),10,2,0,0,[()],[()],{},[()],{})
    
def arroser(plantes:dict,plantes_vie:dict,nb_eau,nb_energie):
    """remet la valeur de arrose a False"""
    nb_plante = -1
    while nb_plante < 0 and not(isinstance(nb_plante,int)):
        try :
            nb_plante = int(input("entrer le nombre de plante a arroser :"))
        except :
            print("valeur invalide")
    if nb_plante > nb_eau or nb_plante > nb_energie:
        print("vous n'avez pas assez d'eau ou d'energie")
        return plantes,plantes_vie,nb_eau,nb_energie
    for i in range(nb_plante):
        try :
            x = int(input("entrer la valeur x : "))
            y = int(input("entrer la valeur y : "))
            if (x,y) in plantes.keys():
                #on peut arroser une plante deja arroser
                arrose,nb_tour,cutivable = plantes_vie[(x,y)]
                plantes_vie[(x,y)] = (False,nb_tour,cutlivable)
                nb_eau -= 1
                nb_energie -= 1
            else:
                print("ce n'est pas une plante")
        except :
            print("valeur invalide , elle sera ignorée")
    return plantes,plantes_vie,nb_eau,nb_energie

def cultiver(plantes:dict,plantes_vie:dict,nb_energie,nb_or):
    """gagne l'or de la plante et la retire du dictionnaire ,on peut cultiver une plante qui n'est pas mur mais on la retire jusye"""
    nb = -1
    while nb < 0 and not(isinstance(nb,int)):
        try:
            nb= int(input("entrer le nombre de plante a cultiver : ")
        except:
            print(" valeur invalide ")
    for i in range(nb):
        try : 
            x = int(input("entrez la valeur x pour la plante a cultiver" ))
            y = int(input("entrez la valeur y pour la plante a cultiver" ))
            if (x,y) in plantes.keys():
                tipe = plantes[(x,y)] 
                arrose,tour,cultivable = plantes_vie[(x,y)]
                if tipe == "a" and cultivable:
                    nb_or += 4
                elif tipe 
def miner():
    pass

def choix_achat():
    """choix entre achat batiment , robot , pioche pour miner,plante """
    pass
def achat_plante(nb_or,nb_aubergine,nb_courgette,nb_chou):
    """propose différent type de plante avec différente propriété"""
    print("choisis la plante à acheter:  \n -courgette :  \"c \" , 1 0r d'achat ,arroser tous les 2 tours ,3 or à la fin aprés l'avoir cultiver au 5 éme tour \n -choux:  \" h \"  2 Or arroser tous les tours, disponible pour cultiver après trois tour,5 or  \n -aubergine : \" a \"  3 or , pas d'eau nécéssaire , cultivable après 5 tours et gagne 4 or  \n -haricot magique , effet inconnu,lettre de selection inconnu,100 or   \n")
    
    choix = input("faite votre choix : ")
    try :
        nb = int(input("nombre a acheter : "))
    except:
        print("vous avez manquer de respect au magasinier , il n'a pas aimer et vous a virer")
        return nb_or,nb_aubegine,nb_courgette,nb_chou
    if nb < 0 :
        print("il est temps de ce reposer")
        return nb_or,nb_aubegine,nb_courgette,nb_chou
    match choix :
        case "c":
            if nb_or < nb:
                print("vous ne posséder pas les fonds nécéssaire, le magisiner c'est énerver et vous a virer")
                return nb_or,nb_aubegine,nb_courgette,nb_chou
            nb_or -= nb
            print(" or restant :",nb_or)
            nb_courgette += nb
            return nb_or,nb_aubergine,nb_courgette,nb_chou
        case "a":
            if nb_or < nb*3:
                print("vous ne posséder pas les fonds , dégagez.")
                return nb_or,nb_aubegine,nb_courgette,nb_chou
            nb_or -= nb*3
            print(" or restant :",nb_or)
            nb_aubergine += nb
            return nb_or,nb_aubergine,nb_courgette,nb_chou
        case "h":
            if nb_or < nb*2:
                print("plein d'éspoire mais pauvre,aurrevoir")
                return nb_or,nb_aubegine,nb_courgette,nb_chou
            nb_or -= nb*2
            print(" or resant :",nb_or)
            nb_chou += nb
            return nb_or,nb_aubergine,nb_courgette,nb_chou
        case "j":
            if nb_or < 100:
                print("vous avez trouvez la lettre mais vous ne posséder pas les fonds")
                return
            print("bravo , vous avez acquérit l'haricot magique , après avoir planter l'haricot et attendu le lendemain rien ne ce passe . Vous décider donc d'attendre 2 semaines , une pousse ridicule mais normal de haricot pousse , vous avez été arnaqué. de colére vous détruiser la pousse.")
            return nb_or-100,nb_aubergine,nb_courgette,nb_chou
        case _:
            print("on n'a pas ce qeu vous demander monsieur , revenez plus tard ")
            return nb_or,nb_aubegine,nb_courgette,nb_chou
        




