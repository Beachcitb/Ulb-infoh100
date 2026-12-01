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
    
    nb_eau=0 #Utilisé juste pour lancer le premier tour
    nb_energie=0 #Idem
    nb_or=0
    nb_champ=0
    nb_puits=manage_bat.nb_puits
    nb_engrais=manage_ressources.debut_engrais()
    nb_energie=manage_ressources.debut_energie()
    while nb_eau>=0 and nb_energie >=0 and nb_or >=0:#ce qui nous fait perdre c'est si on a plus d'eau ou d'énergie ou d'argent
        tour=tour + 1
        nb_or=manage_ressources.manage_or(nb_or,tour)
        nb_eau=manage_ressources.manage_eau(nb_eau,tour,nb_champ,nb_puits)
        
        create_map.afficher_map(ferme)
        print("Information : nb_or =",nb_or,"nb_energie =",nb_energie,"nb_eau =",nb_eau,"nb_engrais =",nb_engrais,"nb_champ =",nb_champ)
        
        #events.events()
        choix=choix_joueur.action_selectionner(ui.afficher_action())
        while choix != 0 and != 1: #permet au joueur d'avoir plusieurs actions par tour
            elif choix == "batiment":
                bat=input("Quelle bâtiment voulez vous construire?\npuits : appuyer sur (p)\nréservoir_eau : appuyer sur (r)\nmarché_fermier : appuyer sur (m)\nchoix:")
                while bat != "p" and bat != "r" and bat != "m":
                    print("La valeur entré n'est pas valide")
                    bat=input("Quelle bâtiment voulez vous construire?\npuits : appuyer sur (p)\nréservoir_eau : appuyer sur (r)\nmarché_fermier (débloqué après avoir construit 10 champs) : appuyer sur (m)\nchoix:")
                print("A quelle position (x,y) voulez vous construire ce batiment?")
                x=input("Donnez la position du x : ")
                while type(x) != int :  #Il reste encore a vérifier qu'elle se trouve dans la map et qu'il n'y a pas déjà un batiment
                    print("La valeur entré n'est pas valide")
                    x=input("Donnez la position du x : ")
                y=input("Donnez la position du y : ")
                while type(y) != int : #Il reste encore a vérifier qu'elle se trouve dans la map et qu'il n'y a pas déjà un batiment
                    print("La valeur entré n'est pas valide")
                    y=input("Donnez la position du y : ")            
        if choix == 0:
            ui.afficher_stat("ressources.json")
            break #find de parti
                  
                
            
        
        
    #def score à faire 
    
    
main()


