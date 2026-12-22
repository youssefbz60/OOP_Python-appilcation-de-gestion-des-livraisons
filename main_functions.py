from exo01 import Client
from exo02 import Colis
from exo03 import Livreur
from exo04 import Livraison
from exo05_06 import LivraisonExpress, LivraisonSecurisee, LivraisonInternationale


# ---------- fonction utilitaire : lire un nombre sans planter ----------
def lire_nombre(message) :
    try :
        return float(input(message).strip())
    except ValueError :
        print("Ce n'est pas un nombre valide.\n")
        return None



# ---------- 1) ajout client ----------
def ajouter_client_app(entreprise) :
    id = input("Identifiant : ").strip()
    nom = input("Nom : ").strip()
    telephone = input("Téléphone : ").strip()
    ville = input("Ville : ").strip()

    if not id or not nom :
        print("Identifiant et nom obligatoires.\n")
        return

    client = Client(id, nom, telephone, ville)
    if entreprise.ajouter_client(client) :
        print("Client ajouté :)\n")
    else :
        print("Cet identifiant existe déjà.\n")



# ---------- 2) ajout livreur ----------
def ajouter_livreur_app(entreprise) :
    id = input("Identifiant : ").strip()
    nom = input("Nom : ").strip()

    if not id or not nom :
        print("Identifiant et nom obligatoires.\n")
        return

    livreur = Livreur(id, nom)
    if entreprise.ajouter_livreur(livreur) :
        print("Livreur ajouté :)\n")
    else :
        print("Cet identifiant existe déjà.\n")



# ---------- 3) ajout livraison (avec ses colis) ----------
def ajouter_livraison_app(entreprise) :
    ref = input("Référence de la livraison : ").strip()
    id_client = input("Identifiant du client : ").strip()
    client = entreprise.clients.get(id_client)

    if not ref :
        print("La référence est obligatoire.\n")
        return
    if client is None :
        print("Ce client n'existe pas.\n")
        return

    destination = input("Destination : ").strip()

    distance = lire_nombre("Distance (km) : ")
    if distance is None :
        return

    print("Type : 1.Standard  2.Express  3.Sécurisée  4.Internationale")
    type_liv = input("Votre choix : ").strip()

    try :
        if type_liv == "1" :
            livraison = Livraison(ref, client, destination, distance)
        elif type_liv == "2" :
            livraison = LivraisonExpress(ref, client, destination, distance)
        elif type_liv == "3" :
            valeur = lire_nombre("Valeur déclarée (DH) : ")
            if valeur is None :
                return

            livraison = LivraisonSecurisee(ref, client, destination, distance, valeur)
        elif type_liv == "4" :
            livraison = LivraisonInternationale(ref, client, destination, distance)
        else :
            print("Type invalide.\n")
            return
    except ValueError as erreur :
        print("Erreur :", erreur, "\n")
        return

    # ajout des colis
    reponse = "o"
    while reponse == "o" :
        ref_colis = input("Référence du colis : ").strip()
        desc = input("Description : ").strip()
        poids = lire_nombre("Poids (kg) : ")

        if poids is not None :
            try :
                colis = Colis(ref_colis, desc, poids)
                livraison.ajouter_colis(colis)
                print("Colis ajouté.")
            except ValueError as erreur :
                print("Erreur :", erreur)
        reponse = input("Ajouter un autre colis ? (o/n) : ").strip().lower()

    if entreprise.ajouter_livraison(livraison) :
        print("Livraison ajoutée :)\n")
    else :
        print("Cette référence existe déjà.\n")


# ---------- 4) recherche ----------

def rechercher_livraison_app(entreprise) :
    ref = input("Référence : ").strip()
    livraison = entreprise.rechercher_livraison(ref)
    if livraison is None :
        print("Livraison introuvable.\n")
    else :
        print(livraison)
        print()


# ---------- 5) affectation ----------
def affecter_livreur_app(entreprise) :
    ref = input("Référence de la livraison : ").strip()
    livraison = entreprise.rechercher_livraison(ref)
    if livraison is None :
        print("Livraison introuvable.\n")

        return

    id_livreur = input("Identifiant du livreur : ").strip()
    livreur = entreprise.livreurs.get(id_livreur)
    if livreur is None :
        print("Livreur introuvable.\n")
        return

    if livraison.affecter_livreur(livreur) :
        print("Livreur affecté :)\n")
    else :
        print("Affectation refusée (statut, colis ou livreur indisponible).\n")


# ---------- 6) fin ----------
def terminer_livraison_app(entreprise) :

    ref = input("Référence de la livraison : ").strip()
    livraison = entreprise.rechercher_livraison(ref)
    if livraison is None :
        print("Livraison introuvable.\n")
    elif livraison.terminer() :
        print("Livraison terminée :)\n")
    else :
        print("Impossible : la livraison n'est pas en cours.\n")


# ---------- 7) annulation ----------
def annuler_livraison_app(entreprise) :
    ref = input("Référence de la livraison : ").strip()
    livraison = entreprise.rechercher_livraison(ref)
    if livraison is None :
        print("Livraison introuvable.\n")

    elif livraison.annuler() :
        print("Livraison annulée.\n")
    else :
        print("Impossible : la livraison n'est plus en attente.\n")


# ---------- 8) consultation ----------
def consulter_app(entreprise) :
    print("1. Livreurs disponibles")
    print("2. Livraisons par statut")
    choix = input("Votre choix : ").strip()

    if choix == "1" :
        liste = entreprise.livreurs_disponibles()
        if not liste :
            print("Aucun livreur disponible.\n")

        for livreur in liste :
            print(livreur.id, "-", livreur.nom)
    elif choix == "2" :
        statut = input("Statut (En attente / En cours / Livrée / Annulée) : ").strip()
        liste = entreprise.livraisons_par_statut(statut)
        if not liste :
            print("Aucune livraison avec ce statut.\n")
        for livraison in liste :
            print(livraison.ref, "-", livraison.statut)
    else :
        print("Choix invalide.\n")


# ---------- 9) statistiques ----------
def statistiques_app(entreprise) :
    stats = entreprise.statistiques()

    for cle, valeur in stats.items() :
        print(f'{cle} : {valeur}')
    print()