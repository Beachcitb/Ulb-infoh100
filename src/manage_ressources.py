"""gérer les differentes ressources , mais pas la population"""
import random
import json


with open("ressources.json","r",encoding="utf-8") as info:
    liste_données=json.load(info)

difficulté=liste_données["difficulté"]


def manage_or(nb_or:int,tour:int,nb_marché_fermier:int,nb_marché_fermier_amélioré:int):
    """or intial depend de la difficulté choisi et nb_or est le nombre d'or par tour"""
    if tour== 0:#initialise la quantité d'or (dépend de la difficulté 1 facile 4 dur)
        nb_or = random.randint(0,10)//difficulté
        return nb_or
    #si achat d'objet , de construction ou minage d'or il faut que le nombre d'or soit mis a jour
    else:
        nb_or=nb_or+nb_marché_fermier+nb_marché_fermier_amélioré   #le marché fermier (batiment) apporte une or par tour et chaque amélioration fait de même
        return nb_or
def is_or(case:tuple,Map:list):
    """regarde si une case possède de l'or"""
    x,y = case
    if Map[x][y] == "#":
        return True
    return False


def manage_eau(nb_eau:int,tour:int,nb_champ:int,nb_puits:int,nb_puits_amélioré:int):
    """gère la ressource d'eau selon les batiments"""
    if tour==0:#initialisation de la quantité d'eau
        nb_eau = random.randint(40,60)-5*difficulté #Commence par un nb élevé mais est à revoir selon le nb de champ que l'on voudrait que le joueur ait et nb de tours totales
    else:
        nb_eau = nb_eau - nb_champ + 5*nb_puits + 6*nb_puits_amélioré
    return nb_eau


def debut_energie():
    """fonction qui génère la quanité d'énergie au début. Celle ci devra être changer pour chaque action -1"""
    nb_energie=random.randint(5,10)-difficulté
    return nb_energie


