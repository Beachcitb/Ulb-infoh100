""" gére les batiments , leurs niveaux , consomation , production"""
nb_puits=0
nb_réservoir_eau=0
nb_marché_fermier=0
nb_puits_amélioré=0
nb_réservoir_eau_amélioré=0
nb_marché_fermier_amélioré=0

def puits(nb_or:int,nb_puits:int):
    """fonction qui modifie les variables lié à la construction d'un puits, affichage qui reste à faire"""
    if nb_or > 0:
        nb_puits=nb_puits+1
        nb_or=nb_or-1
        construction="oui" #Variable qui va mener au code en bas de cette fonction
        return construction,nb_or,nb_puits
    else :
        print("Vous n'avez pas assez de pièce d'or pour effectuer cette action")
        construction="non"
        return construction,nb_or,nb_puits
        
def réservoir_eau(nb_or:int,nb_réservoir_eau:int):
    """fonction qui modifie les variables lié à la construction d'un reservoir d'eau, affichage qui reste à faire"""
    if nb_or>1:
        nb_réservoir_eau = nb_réservoir_eau + 1
        nb_or=nb_or-2
        construction="oui"
        return construction,nb_or, nb_réservoir_eau
    else :
        print("Vous n'avez pas assez de pièce d'or pour effectuer cette action")
        construction="non"
        return construction,nb_or,nb_puits

    
def marché_fermier(nb_or:int,nb_marché_fermier:int):
    """fonction qui modifie les variables lié à la construction d'un marché fermier, affichage qui reste à faire"""
    if nb_or > 4:
        nb_marché_fermier = nb_marché_fermier + 1
        nb_or=nb_or-5
        construction="oui"
        return construction,nb_or, nb_marché_fermier
    else :
        print("Vous n'avez pas assez de pièce d'or pour effectuer cette action")
        construction="non"
        return construction,nb_or,nb_marché_fermier

    
def améliorer(nb_or:int,nb_puits:int,nb_réservoir_eau:int,nb_marché_fermier:int,nb_puits_amélioré:int,nb_réservoir_eau_amélioré:int,nb_marché_fermier_amélioré:int,choix:str):
    """fonction qui permet d'améliorer les bâtiments, chaque batiment peut être de niveau 1 ou 2 ce qui sera représenté comme m et M par exemple sur la map"""
    ''''if nb_réservoir_eau==0 and nb_puits==0 and nb_marché_fermier==0:
        return "Vous n'avez aucun batiment à améliorer"
    choix=input("Que voulez vous améliorer?\npuits : appuyez sur (p)\nréservoir_eau : appuyez sur (r)\nmarché_fermier : appuyez sur (m)\nchoix: ")
    while choix != "p" and choix != "r" and choix != "m":
        print("La valeur entré n'est pas valide")
        choix=input("Que voulez vous améliorer?\npuits (cout : 1 nb_or / effet : +6 nb_eau par tour) : appuyez sur (p)\nréservoir_eau (cout : 2 nb_or / effet : +10 nb_eau pour l'événement pluie) : appuyez sur (r)\nmarché_fermier (cout :4 nb_or / effet : +1 nb_or par tour) : appuyez sur (m)\nchoix: ")
    '''
    if choix=="p":
        if nb_or <1:
            print ("Vous n'avez pas assez de pièce d'or pour améliorer ce batiment")
            return nb_or,nb_puits_amélioré
        else:
            nb_or=nb_or-1 
            nb_puits_amélioré=nb_puits_amélioré+1
            return nb_or,nb_puits_amélioré
    elif choix =="r":
        if nb_or <2:
            print( "Vous n'avez pas assez de pièce d'or pour améliorer ce batiment")
            return nb_or,nb_réservoir_eau_amélioré
        else:
            nb_or=nb_or-2 
            nb_réservoir_eau_amélioré=nb_réservoir_eau_amélioré+1
            return nb_or,nb_réservoir_eau_amélioré
    elif choix =="m":
        if nb_or <4:
            print( "Vous n'avez pas assez de pièce d'or pour améliorer ce batiment")
            return nb_or,nb_marché_fermier_amélioré
        else:
            nb_or=nb_or-4 
            nb_marché_fermier_amélioré=nb_marché_fermier_amélioré+1
            return nb_or,nb_marché_fermier_amélioré
            
def afficher_bat(Map:list,niveau:int,type:str):
    """doit prendre en argument le type de batiment et son niveau , la map puis prends en input la pos que le joueur veut et le met a jour dans la map"""
    pass



    
