""" gére la population , sont nombre ,sa survit , produit et consommation """

def initialisation_nb_robot(difficulté):
    nb_robot=5-difficulté
    return nb_robot
    
    

def énergie_robots(nb_energie:int,nb_robot:int):
    """fonction qui définit le nb d'énergie qu'ajoute les robots chaque tour(1 énergie par robot)"""
    nb_energie=nb_energie+nb_robot
    return nb_energie
    
