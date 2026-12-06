""" gére la population , sont nombre ,sa survit , produit et consommation """

def initialisation_nb_robot(difficulté):
    if difficulté == 1 or difficulté == 2:
        nb_robot=2
    else:
        nb_robot=1
    return nb_robot
    
    

def énergie_robots(nb_energie:int,nb_robot:int):
    """fonction qui définit le nb d'énergie qu'ajoute les robots chaque tour(1 énergie par robot)"""
    nb_energie=nb_energie+nb_robot
    return nb_energie
    

