from exo01 import *
from exo02 import *
from exo03 import *
from exo04 import *

class EntrepriseLivraison :
    def __init__(self, nom) :
        self.nom = nom 
        self.clients = {} 
        self.livreurs = {}
        self.livraisons = {}
        
    def ajouter_client(self, client) :
        if client.id in self.clients :
            return False 
        else :
            self.clients[client.id] = client
        return True

    def ajouter_livreur(self, livreur) :
        if livreur.id in self.livreurs :
            return False 
        else :
            self.livreurs[livreur.id] = livreur
            return True 

    def ajouter_livraison(self, livraison) :
        if livraison.reference in self.livraisons :
            return False
        if livraison.client is not self.clients[livraison.client.id] :
            return False 
        else :
            self.livraisons[livraison.reference] = livraison
            return True
        
    def rechercher_livraison(self, reference) :
        for key,_ in self.livraisons :
            if reference == key :
                return True 
        return False 
                
    def  livreurs_disponibles(self) :
        list_livreur  = []
        for _,livreur in self.livreurs :
            if livreur.disponible :
                list_livreur.append(livreur)
        return list_livreur
        
    def livraisons_par_statut(self, statut) : 
        results = []
        for livraison in self.livraisons.values() :
            if livraison.statut == statut :
                results.append(livraison)
        return results 

    def chiffre_affaires(self) :
        total = 0 
        for livraison in self.livraisons_par_statut('Livree') :
            total += livraison.calculer_tarif()
        return total 
        
    def statistiques(self) :
        return {
            'nombre_clients' : len(self.clients),
            'nombre_livreurs' : len(self.livreurs),
            'nombre_livraisons' : len(self.livraisons),
            'en_attente' : len(self.livraisons_par_statut('En attente')),
            'en_cours' : len(self.livraisons_par_statut('En cours')),
            'livrees' : len(self.livraisons_par_statut('Livree')),
            'annulees' : len(self.livraisons_par_statut('Annulee')),
            'chiffre_affaires' : self.chiffre_affaires()
        }


# --------------------------- test ---------------------------
entreprise = EntrepriseLivraison("Express Maroc")
entreprise.ajouter_client(c1)
entreprise.ajouter_livreur(l1)
entreprise.ajouter_livraison(d1)
print(entreprise.statistiques())

# --------------------------- resultats ---------------------------

{'nombre_clients': 1, 'nombre_livreurs': 1, 'nombre_livraisons': 1, 'en_attente': 0, 'en_cours': 0, 'livrees': 1, 'annulees': 0, 'chiffre_affaires': 81.0}
