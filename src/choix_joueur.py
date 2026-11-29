import ui

import ui

def action_selectionner(choix:str):
    """performe une fonction spécifique ex constuire un batiment etc.. en fonction du choix du joueur"""
    """si la fonction retourne 0 cela veut dire que c'est un arret brutal"""
    match choix:
        case "f":#fin de partie
            return 0
        case "$":#achat 
            return 1
        case "b":#batiments
            return 1
        case "a":#actions
            selection_action()
            return 0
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
            planter()
        case "c":
            cultiver()
        case "m":
            miner()
        case _:
            print("choix invalide.")
            selection_action()

def planter(Map:list,nb_aubergine,nb_courgette,nb_chou):
    """plante les plantes"""
    print("choisissez le nombre de plante a planter (planter coute 1 énergie)")
    choix = input( "'a' aubergine ,'c' courgette , 'h' chou ")
    match choix:
        case "a":
            pass
        case "c":
            pass
        case "h":
            pass
        case _:
            print("choix invalide")
            planter()


def arroser():
    pass
def cultiver():
    pass
def miner():
    pass

def choix_achat():
    """choix entre achat batiment , robot , pioche pour miner,plante """
    pass
def achat_plante(nb_or,nb_aubergine,nb_courgette,nb_chou):
    """propose différent type de plante avec différente propriété"""
    print("choisis la plante à acheter:  \n -courgette :  \"c \" , 1 0r d'achat ,arroser tous les 2 tours ,3 or à la fin aprés l'avoir cultiver au 5 éme tour \n -choux:  \" h \"  2 Or arroser tous les tours, disponible pour cultiver après trois tour,5 or  \n - aubergine : \" a \"  3 or , pas d'eau nécéssaire , cultivable après 5 tours et gagne 4 or  \n - haricot magique , effet inconnu,lettre de selection inconnu,100 or   \n")
    
    choix = input("faite votre choix : ")
    try :
        nb = int(input("nombre a acheter : "))
    except :
        print("vous avez manquer de respect au magasinier , il n'a pas aimer et vous a virer")
        return
    if nb < 0 :
        print("il est temps de ce reposer")
        return
    match choix :
        case "c":
            if nb_or < nb:
                print("vous ne posséder pas les fonds nécéssaire, le magisiner c'est énerver et vous a virer")
                return
            nb_or -= nb
            print(" or restant :",nb_or)
            nb_courgette += nb
        case "a":
            if nb_or < nb*3:
                print("vous ne posséder pas les fonds , dégagez.")
                return
            nb_or -= nb*3
            print(" or restant :",nb_or)
            nb_courgette += nb
        case "h":
            if nb_or < nb*2:
                print("plein d'éspoire mais pauvre,aurrevoir")
                return
            nb_or -= nb*2
            print(" or resant :",nb_or)
            nb_chou += nb
        case "j":
            if nb_or < 100:
                print("vous avez trouvez la lettre mais vous ne posséder pas les fonds")
                return
            print("bravo , vous avez acquérit l'haricot magique , après avoir planter l'haricot et attendu le lendemain rien ne ce passe . Vous décider donc d'attendre 2 semaines , une pousse ridicule mais normal de haricot pousse , vous avez été arnaqué. de colére vous détruiser la pousse.")
        case "_":
            print("on n'a pas ce qeu vous demander monsieur , revenez plus tard ")
            return
        

achat_plante()




