import ui

'''def action_selectionner(choix:str):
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
            return 1
        case "s":#stop du tour
            return 1
        case _:
            print("La valeur entré n'est pas valide")
            return action_selectionner(ui.afficher_action())'''

def action_selectionner(choix:str):
    """performe une fonction spécifique ex constuire un batiment etc.. en fonction du choix du joueur"""
    """si la fonction retourne 0 cela veut dire que c'est un arret brutal"""
    match choix:
        case "f":#fin de partie
            return 0
        case "$":#achat 
            return "achat"
        case "b":#batiments
            return "batiment"
        case "a":#actions
            return "actions"
        case "s":#stop du tour
            return "stop du tour"
        case _:
            print("La valeur entré n'est pas valide")
            return action_selectionner(ui.afficher_action())




