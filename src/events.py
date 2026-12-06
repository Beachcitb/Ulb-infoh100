""" gére les évenements : ce qui ce passe et leurs probabilités """
import random
import json


def sécheresse(nb_eau:int,difficulté):
    """fonction qui détérmine les pertes du à la sécheresse selon la difficulté"""
    if nb_eau >= 8:
        pertes= random.randint(1,(nb_eau//2)//(5-difficulté)) #Avec difficulté de 1 à 4
        nb_eau = nb_eau - pertes
        print("Une période de sécheresse vous fait perdre",pertes,"unité(s) d'eau")
    else:# Si nb_eau < 8 alors (nb_eau//2)//(5-difficulté) peut donner 0 donc ici cas spécifique
        pertes=min(nb_eau,2*difficulté)
        nb_eau = nb_eau - pertes
        print("Une période de sécheresse vous fait perdre",pertes,"unité(s) d'eau")
    return nb_eau
  
def pluie(nb_eau:int,nb_réservoir_eau:int,nb_réservoir_eau_amélioré:int,difficulté):
    """fonction qui détérmine l'impacte d'une pluie sur le nb_eau en fonction de la difficulté et du nb de reservoir d'eau (batiment) construit"""
    gain=random.randint(10,30-2*difficulté) + 10*nb_réservoir_eau_amélioré #on gagne une quantité d'eau selon la difficulté
    nb_eau=nb_eau+gain+(gain//2)*nb_réservoir_eau #la pluie apporte un certain gain et si construit chaque reservoir va aussi rapporter la moitié
    print("Une forte pluie vous apporte",gain+(gain//2)*nb_réservoir_eau,"unité(s) d'eau")
    if nb_réservoir_eau >=1:
        print("Les réservoirs d'eau vous ont permis de récupérer",(gain//2)*nb_réservoir_eau,"unité(s) d'eau de plus")
    if nb_réservoir_eau_amélioré >=1:
        print("Les améliorations des réservoirs d'eau vous ont permis de récupérer",10*nb_réservoir_eau_amélioré,"unité(s) d'eau de plus")
    return nb_eau

def jeu_de_chance(nb_or:int):
    """fonction qui propose au joueur de miser un certain nombre d'or. Il a une chance sur deux de récupérer le double, sinon il perd tout"""
    or_proposé=random.randint(1,4)
    
    choix=input("Un autre fermier  vous propose un jeu de hasard. Miseriez-vous "+str(or_proposé)+" pièce(s) d'or pour tenter de doubler votre mise ?  Jouer ? \n Non: 1 \n Oui: 2 \n Réponse: ")
    while choix != "1" and choix != "2":
        choix=input("Mauvaise entrée, appuyer 1 pour non et 2 pour oui: ")
    if choix == "1":
        return nb_or
    elif choix == "2":
        if nb_or < or_proposé:
            print( "Vous n'avez pas assez de pièce pour jouer.")
            return nb_or
        else:
            decision=random.randint(1,2)
            if decision==1:
                print("Vous avez gagnez ! Vous recevez",or_proposé,"pièce(s) d'or")
                nb_or=nb_or+or_proposé
            elif decision==2:
                print("Vous avez perdu ! Vous perdez",or_proposé,"pièce(s) d'or")
                nb_or=nb_or-or_proposé
            return nb_or
    
    
def events(nb_or:int,nb_eau:int,nb_réservoir_eau:int,nb_réservoir_eau_amélioré:int,difficulté):
    """fonction qui détérmine quand et quel événement va apparaître"""
    apparition_événement=random.randint(1,3)
    if apparition_événement==1: #Une chance sur trois qu'un événément se produise à un tour
        quel_événement=random.randint(1,2) #On va changer le deuxieme terme en fonction du nombre d'événements que l'on a
        if quel_événement==1:
            nb_eau = sécheresse(nb_eau,difficulté)
            return nb_or,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré
        elif quel_événement==2:
            nb_eau = pluie(nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré,difficulté)
            return nb_or,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré
    elif apparition_événement==2: #Une chance sur trois que le joueur soit proposé de miser de l'argent
        nb_or=jeu_de_chance(nb_or)
        return nb_or,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré
    elif apparition_événement==3: #renvoit les paramètres inchangés si aucun événement
        return nb_or,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré
    return nb_or,nb_eau,nb_réservoir_eau,nb_réservoir_eau_amélioré

