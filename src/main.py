"""centralise le code et créer la boucle de jeux"""

import create_map
import events
import manage_bat
import afficher_histoire
import ui
import manage_ressources
import manage_population
import json
import random 
import choix_joueur



def main():
    """ce charge de tous mettre ensemble dans une boucle de jeux"""
    #afficher_histoire.introduction("histoire_ecrite.txt")
    #print("-" * 140)
    tour=-1 # Le jeu n'a pas encore commencé
    seed = ui.demander_seed()
    difficulté = ui.demander_difficulté()
    with open("ressources.json","w",encoding="utf-8") as info:
        json.dump({"seed":seed,"difficulté":difficulté},info)
    random.seed(seed)
    ferme = create_map.create_map()#la ferme/map
    
    #La majorité des ressources sont fixés à 0 pour commencer le jeu
    nb_eau=0
    nb_energie=0 
    nb_or=0
    nb_champ=0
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
        tour=tour + 1
        nb_or=manage_ressources.manage_or(nb_or,tour,nb_marché_fermier,nb_marché_fermier_amélioré)
        nb_eau=manage_ressources.manage_eau(nb_eau,tour,nb_champ,nb_puits,nb_puits_amélioré)
        
        create_map.afficher_map(ferme)
        print("Voici les informations pour ce tour : nb_or =",nb_or,"nb_energie =",nb_energie,"nb_eau =",nb_eau,"nb_engrais =",nb_engrais,"nb_robot =",nb_robot,"nb_champ =",nb_champ)
        
        #events.events()
        choix=choix_joueur.action_selectionner(ui.afficher_action(),ferme,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré)
        while choix != 0 and choix != 1: #permet au joueur d'avoir plusieurs actions par tour
            pass 
        if choix == 0:
            ui.afficher_stat("ressources.json")
            break #find de parti
                  
                
            
        
        
    #def score à faire 
    
    
main()

