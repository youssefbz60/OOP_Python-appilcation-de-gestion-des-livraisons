from exo01 import *
from exo02 import *
from exo03 import *

class HistoriqueLivraison :
    def __init__(self) :
        self.events = []
    def ajouter_evenement(self, message) : 
        if message :
            self.events.append(message)
    def afficher(self) :
        for event in self.events :
            print(event) 
    
class Livraison :
    def __init__(self, reference, client, destination, distance) :
        if distance <= 0 :
            raise ValueError('distance invalide') 
        if not client :
            raise ValueError('client invalid')
        self.reference = reference 
        self.client = client 
        self.livreur = None
        self.destination = destination
        self.distance = distance 
        self.colis = []
        self.statut = 'En attente'
        self.historique = HistoriqueLivraison()
        self.historique.ajouter_evenement('Livraision cree.')
    
    def ajouter_colis(self, colis) :
        if not (self.statut == 'En attente') :
            return False 
        if colis in self.colis :
            return False 
        self.colis.append(colis) 
        self.historique.ajouter_evenement(f'colis {colis.reference} ajoute.')
        return True 
    
    def poids_total(self) :
        total = 0
        for colis in self.colis :
            total += colis.poids 
        return total 

    def affecter_livreur(self, livreur) :
        if self.statut != 'En attente' :
            return False 
        if self.colis == [] :
            return False 
        if not livreur.disponible :
            return False
        self.livreur = livreur
        livreur.affecter()
        self.statut = 'En cours'
        self.historique.ajouter_evenement(f'Livreur {livreur.id} affecte.')
        return True 

    def terminer(self) :
        if self.statut != 'En cours' :
            return False 
        self.livreur.terminer_livraison()
        # self.livreur.nbr_liv += 1  cela deja fait par terminer_livr..
        self.statut = 'Livree'
        self.historique.ajouter_evenement('Livraison terminee')
        return True
    
    def annuler(self) :
        if self.statut != 'En attente' :
            return False 
        self.statut = 'Annulee'
        self.historique.ajouter_evenement('livraison annulee')
        return True 

    def __str__(self) :
        return (
            f'referenceerence : {self.referenceerence}\n'
            f'Client : {self.client}\n'
            f'Destination : {self.destination}\n'
            f'Distance : {self.distance}\n'
            f'Statut : {self.statut}\n'
            f'Poids total : {self.poids_total()}'
        )

    # exo 5 :
    # tarif = frais_fixe + (km * km/dh) + (kg * kg/dh)
    def calculer_tarif(self) :
        return 20 + (self.distance * 0.5) + (self.poids_total() * 2)
        
# --------------------- test  ---------------------

d1 = Livraison("D001", c1, "Fès", 100)
d1.ajouter_colis(p1)
d1.ajouter_colis(p2)
if __name__ == '__main__' :
    print(d1.poids_total())

d1.affecter_livreur(l1)
if __name__ == '__main__' :
    print(d1.statut, l1.disponible)

d1.terminer()
if __name__ == '__main__' :
    print(d1.statut, l1.disponible)
    d1.historique.afficher()

# --------------------- results  ---------------------

# 5.5
# En cours False
# Livree True
# Livraision cree.
# colis P001 ajoute.
# colis P002 ajoute.
# Livreur L001 affecte.
# Livraison terminee