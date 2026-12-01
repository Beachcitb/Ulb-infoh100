""" gére les batiments , leurs niveaux , consomation , production"""
nb_puits=0
nb_réservoir_eau=0
nb_marché_fermier=0
nb_puits_amélioré=0
nb_réservoir_eau_amélioré=0
nb_marché_fermier_amélioré=0

def puits(nb_or:int,nb_puits:int):
    """fonction qui modifie les variables lié à la construction d'un puits, affichage qui reste à faire"""
    if nb_or >= 1:
        nb_puits=nb_puits+1
        
        nb_or=nb_or-1
        return nb_or,nb_puits
    else:
        return "Vous n'avez pas assez de pièce d'or pour effectuer cette action"
    
def réservoir_eau(nb_or:int,nb_réservoir_eau):
    """fonction qui modifie les variables lié à la construction d'un reservoir d'eau, affichage qui reste à faire"""
    if nb_or >=2:
        nb_réservoir_eau = nb_réservoir_eau + 1
        nb_or=nb_or-2
        return nb_or, nb_réservoir_eau
    else:
        return "Vous n'avez pas assez de pièce d'or pour effectuer cette action"
    
def marché_fermier(nb_or:int,nb_marché_fermier:int):
    """fonction qui modifie les variables lié à la construction d'un marché fermier, affichage qui reste à faire"""
    if nb_or >=5:
        nb_marché_fermier = nb_marché_fermier + 1
        nb_or=nb_or-5
        return nb_or, nb_marché_fermier
    else:
        return "Vous n'avez pas assez de pièce d'or pour effectuer cette action"

def radis(nb_or:int,tour:int):
    """fonction qui détérmine le nb de tour que faut à une culture de radis de pousser et rapporter de l'or"""
    tour_départ=tour
    if tour_départ+2 == tour:
        nb_or=nb_or+1
    return nb_or
    
def améliorer(nb_or:int,nb_puits:int,nb_réservoir_eau:int,nb_marché_fermier:int,nb_puits_amélioré:int,nb_réservoir_eau_amélioré:int,nb_marché_fermier_amélioré:int):
    """fonction qui permet d'améliorer les bâtiments, chaque batiment peut être de niveau 1 ou 2 ce qui sera représenté comme m et M par exemple sur la map"""
    if nb_réservoir_eau==0 and nb_puits==0 and nb_marché_fermier==0:
        return "Vous n'avez aucun batiment à améliorer"
    choix=input("Que voulez vous améliorer?\npuits : appuyez sur (p)\nréservoir_eau : appuyez sur (r)\nmarché_fermier : appuyez sur (m)\nchoix: ")
    while choix != "p" and choix != "r" and choix != "m":
        print("La valeur entré n'est pas valide")
        choix=input("Que voulez vous améliorer?\npuits (cout : 1 nb_or / effet : +6 nb_eau par tour) : appuyez sur (p)\nréservoir_eau (cout : 2 nb_or / effet : +10 nb_eau pour l'événement pluie) : appuyez sur (r)\nmarché_fermier (cout :4 nb_or / effet : +1 nb_or par tour) : appuyez sur (m)\nchoix: ")
    if choix=="p":
        if nb_puits_amélioré == nb_puits:
            return "Il n'est plus possible d'améliorer ce batiment"
        else:
            if nb_or <1:
                return "Vous n'avez pas assez de pièce d'or pour améliorer ce batiiment"
            else:
                nb_or=nb_or-1 
                nb_puits_amélioré=nb_puits_amélioré+1
                return nb_or,nb_puits_amélioré
    elif choix =="r":
        if nb_réservoir_eau_amélioré == nb_réservoir_eau:
            return "Il n'est plus possible d'améliorer ce batiment"
        else:
            if nb_or <2:
                return "Vous n'avez pas assez de pièce d'or pour améliorer ce batiiment"
            else:
                nb_or=nb_or-2 
                nb_réservoir_eau_amélioré=nb_réservoir_eau_amélioré+1
                return nb_or,nb_réservoir_eau_amélioré
    elif choix =="m":
        if nb_marché_fermier_amélioré == nb_marché_fermier:
            return "Il n'est plus possible d'améliorer ce batiment"
        else:
            if nb_or <4:
                return "Vous n'avez pas assez de pièce d'or pour améliorer ce batiiment"
            else:
                nb_or=nb_or-4 
                nb_marché_fermier_amélioré=nb_marché_fermier_amélioré+1
                return nb_or,nb_marché_fermier_amélioré
            
def afficher_bat(Map:list,niveau:int,type:str):
    """doit prendre en argument le type de batiment et son niveau , la map puis prends en input la pos que le joueur veut et le met a jour dans la map"""
    pass



    
