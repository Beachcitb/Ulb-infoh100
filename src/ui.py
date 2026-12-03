"""gére l'interface utilisateurs, les différents choix qu'il peut faire """


def demander_difficulté():
    """demande la difficulté au joueur et verifie quel est valide"""
    difficulté = 0
    try :
        difficulté = int(input("Choisi la difficulté (de 1 à 4 avec 1 le plus facile et 4 le plus difficile) : "))
    except : 
        print("La valeur est invalide")
    while not(isinstance(difficulté,int)) or difficulté < 1 or difficulté > 4:
        try :
            difficulté = int(input("Entrer une valeur valide ici :"))
        except :
            print("La valeur est invalide")

    return difficulté
def demander_seed():
    """fonction pour demander la seed"""
    seed = input("Enter une seed , cela peut être n'importe quel type de valeur (integer, float, str...) : ")
    return seed

def afficher_stat(fichier_json):
    """affiche les informations """
    info_gen = "Game avec difficulté : {difficulté} et seed : {seed}"
    txt = "tu as pour ce tour: {nb_or} gold ,{nb_eau} d'unité d'eau,{nb_energie} d'énergie,{nb_engrais} unité d'engrais,{nb_robot} de robot qui travail pour toi"
    with open(fichier_json,"r",encoding="utf-8") as info :
        """manque la structure du fichier json avec les quantité d'eau etc ..."""
        print(info_gen.format(difficulté=difficulté,seed=seed))
        print(txt.format(nb_or=nb_or,nb_eau=nb_eau,nb_energie=nb_energie,nb_engrais=nb_engrais,nb_robot=nb_robot))

def afficher_action():
    """afficher les choix et construction possible , viendra plus tard"""
    print("Si vous voulez voir le magasin (bâtiment,robots,plantes) : appuyez sur \"m\"\nSi vous voulez améliorer un batiment : appuyez sur \"b\"\nSi vous voulez faire une action(planter/ utiliser de l'engrais..) : appuyez sur \"a\" \nSi vous voulez stopper le tour : appuyez sur \"s\" \nSi vous voulez finir la partie : appuyez sur \"f\" \n")
    return input("choix : ")

