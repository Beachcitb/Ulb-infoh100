"""centralise le code et créer la boucle de jeux"""

import json
import create_map
import events
import manage_bat
import afficher_histoire
import ui
import manage_ressources
import manage_population
import random 
import choix_joueur
import gestion_plantes
import datetime

with open("ressources.json", "r", encoding="utf-8") as info:
    data = json.load(info)
with open("prec.json", "r", encoding="utf-8") as prec:
    data_prec = json.load(prec)
data_prec["game"+datetime.datetime.now().strftime("%Y-%m-%d_%H:%M-%S")] = data
with open("prec.json", "w", encoding="utf-8") as prec:
    json.dump(data_prec, prec)
with open("ressources.json", "w", encoding="utf-8") as info:
    json.dump({}, info)

def main():
    """ce charge de tous mettre ensemble dans une boucle de jeux"""
    afficher_histoire.introduction("histoire_ecrite.txt")
    ui.explication()
    print("-" * 140)
    tour=0 # Le jeu n'a pas encore commencé
    seed = ui.demander_seed()
    difficulté = ui.demander_difficulté()
    random.seed(seed)
    ferme = create_map.create_map()#la ferme/map
    #pour mettre fin au jeu:
    fin = False
    #La majorité des ressources sont fixés à 0 pour commencer le jeu
    plante_morte = 0
    nb_eau=0
    nb_energie=0 
    nb_or=0
    nb_champ=0
    nb_aubergine=0
    nb_courgette=0
    nb_chou=0
    plantes={}
    plantes_vie={}
    #Les bâtiments sont également fixés à 0 comme dans le fichier manage_bat
    nb_puits=manage_bat.nb_puits
    nb_réservoir_eau=manage_bat.nb_réservoir_eau
    nb_marché_fermier=manage_bat.nb_marché_fermier
    nb_puits_amélioré=manage_bat.nb_puits_amélioré
    nb_réservoir_eau_amélioré=manage_bat.nb_réservoir_eau_amélioré
    nb_marché_fermier_amélioré=manage_bat.nb_marché_fermier_amélioré
    nb_robot=manage_population.initialisation_nb_robot(difficulté)
    #Certaine ressources peuvent directement être générerer aléatoirement
    nb_engrais=manage_ressources.debut_engrais()
    nb_energie=manage_ressources.debut_energie()
    while nb_eau>=0 and nb_energie >=0 and nb_or >=0:#ce qui nous fait perdre c'est si on a plus d'eau ou d'énergie ou d'argent
        if fin or plante_morte >= 10:
            print("fin de partie , nb_plante_morte = ",plante_morte)
            break
        choix=2#permet de lancer la boucle au début (2=continuer)
        nb_or=manage_ressources.manage_or(nb_or,tour,nb_marché_fermier,nb_marché_fermier_amélioré)
        nb_eau=manage_ressources.manage_eau(nb_eau,tour,nb_champ,nb_puits,nb_puits_amélioré)
        nb_energie=manage_population.énergie_robots(nb_energie,nb_robot)
        tour=tour + 1
        if tour == 1: #Juste pour marquer le début du premier tour, ensuit les ----- se feront à chaque fin de tour
            print("-" * 140)
            print("-" * 140)
        print("Tour : ", tour)
        create_map.afficher_map(ferme)
        print("Voici les informations pour ce tour : nb_or =",nb_or,"nb_energie =",nb_energie,"nb_eau =",nb_eau,"nb_engrais =",nb_engrais,"nb_robot =",nb_robot,"nb_champ =",nb_champ,"nb_aubergine = ",nb_aubergine,"nb_chou = ",nb_chou,"nb_courgette = ",nb_courgette)
        print("Les robots vous permettent d'avoir",nb_robot,"énergie en plus pour ce tour")
        nb_or,nb_engrais,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré = events.events(nb_or,nb_engrais,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré,difficulté)       
        while True: #permet au joueur d'avoir plusieurs actions par tour
            choix,ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot=choix_joueur.action_selectionner(ui.afficher_action(),ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot)
            if choix == 0:
                ui.afficher_stat("ressources.json",nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot,seed,difficulté)
                fin = True
                break #find de parti
            if choix == 1:
                print("-" * 140)
                print("-" * 140)
                plantes,plantes_vie,plante_morte = gestion_plantes.update_plantes(plantes,plantes_vie,ferme,plante_morte)
                gestion_plantes.affichage_plantes(plantes, plantes_vie, ferme)
                break
            else :
                print("-" * 140)
                print("Voici les informations après cette action : nb_or =",nb_or,"nb_energie =",nb_energie,"nb_eau =",nb_eau,"nb_engrais =",nb_engrais,"nb_robot =",nb_robot,"nb_champ =",nb_champ,"nb_aubergine = ",nb_aubergine,"nb_chou = ",nb_chou,"nb_courgette = ",nb_courgette)
                gestion_plantes.affichage_plantes(plantes,plantes_vie,ferme)
                create_map.afficher_map(ferme)
        
    
    if  nb_eau < 0:
        print("Vous avez perdu en raison en raison de manque d'eau!")
    if  nb_energie < 0:
        print("Vous avez perdu en raison en raison de manque d'énergie!")
    if  nb_or < 0:
        print("Vous avez perdu en raison en raison de manque de pièce d'or!")
        
    #def score à faire 
    
    
main()
#Toute les variables : ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot

