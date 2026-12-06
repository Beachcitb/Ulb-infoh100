"""gére l'interface utilisateurs, les différents choix qu'il peut faire """
import json 
def explication():
    print("Bonjour et bienvenue ! Voici ce que vous devez faire : acheter , planter ,arroser et maintenir les plantes en vie. Elles sont en orange quand elles doivent être arrosé et en rouge quand elle doivent être cultivé,si vous ne le faite pas au bon tours elles meurent. Chaque robot que vous avez vous permet de gagner 1 énergie par tour et ainsi réalisé plus d'actions. Attention ! Une mauvaise gestion de l'energie et de l'eau peut causer la mort de beaucoup de plantes et finir la partie si il y'en a 10 mortes. Votre but : devenir le plus riche possible.")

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

def afficher_stat(fichier_json,nb_or,nb_puits,nb_réservoir_eau,nb_marché_fermier,nb_puits_amélioré,nb_réservoir_eau_amélioré,nb_marché_fermier_amélioré,nb_energie,nb_aubergine,nb_courgette,nb_chou,plantes,plantes_vie,nb_eau,nb_robot,seed,difficulté):
    print("Info générale : ")
    print("\t seed = " ,seed)
    print("\t difficulté = " ,difficulté)

    print("-"*10)
    print("Ressources :")
    print("\t nb_eau = " ,nb_eau)
    print("\t nb_or = " ,nb_or)
    print("\t nb_energie = " ,nb_energie)
    print("\t nb_chou = " ,nb_chou)
    print("\t nb_aubergine = " ,nb_aubergine)
    print("\t nb_courgette = " ,nb_courgette)
    
    print("-"*10)
    print("Batiments : ")
    print("\t nb_marché_fermier = " ,nb_marché_fermier)
    print("\t nb_réservoir_eau = " ,nb_réservoir_eau)
    print("\t nb_puits = " ,nb_puits)
    print("\t nb_marché_fermier_amélioré = " ,nb_marché_fermier_amélioré)
    print("\t nb_réservoir_eau_amélioré = " ,nb_réservoir_eau_amélioré)
    print("\t nb_puits_amélioré = " ,nb_puits_amélioré)
    print("\t nb_robot = " ,nb_robot)

    data = {"Ressources" : {"nb_eau" :nb_eau,"nb_or " :nb_or,"nb_energie " :nb_energie,"nb_chou  " :nb_chou, "nb_aubergine " :nb_aubergine, "nb_courgette":nb_courgette},"Info" : {"seed":seed,"difficulté":difficulté},"Batiments" : { "nb_marché_fermier " :nb_marché_fermier," nb_réservoir_eau " :nb_réservoir_eau," nb_puits " :nb_puits," nb_marché_fermier_amélioré  " :nb_marché_fermier_amélioré, "nb_réservoir_eau_amélioré  " :nb_réservoir_eau_amélioré,"nb_puits_amélioré " :nb_puits_amélioré,"nb_robot" :nb_robot}}
    """affiche les informations et les enregistre en fin de partie"""
    with open(fichier_json,"w",encoding="utf-8") as info :
        json.dump(data,info)

def afficher_action():
    """afficher les choix et construction possible , viendra plus tard"""
    print("Si vous voulez voir le magasin (bâtiment,robots,plantes) : appuyez sur \"m\"\nSi vous voulez améliorer un batiment : appuyez sur \"b\"\nSi vous voulez faire une action(planter/ utiliser de l'engrais..) : appuyez sur \"a\" \nSi vous voulez stopper le tour : appuyez sur \"s\" \nSi vous voulez finir la partie : appuyez sur \"f\" \n")
    return input("choix : ")


