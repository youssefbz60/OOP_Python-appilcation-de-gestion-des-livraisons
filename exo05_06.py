from exo01 import Client
from exo02 import Colis
from exo04 import Livraison

# les questions 2 et 3 de l'exercice 05 
class LivraisonExpress(Livraison) :
    def calculer_tarif(self) :
        return 40 + (self.distance * 0.8) + (self.poids_total() * 3)

class LivraisonSecurisee(Livraison) :
    def __init__(self, reference, client, destination, distance, valeur_declaree) :
        if valeur_declaree < 0 :
            raise ValueError('la valeur declarer doit etre positif')
        super().__init__(reference, client, destination, distance)        
        self.valeur_declaree = valeur_declaree 
    
    def calculer_tarif(self) :
        return 30 + (0.6 * self.distance) + (2.5 * self.poids_total()) + (0.02 * self.valeur_declaree)

class LivraisonInternationale(Livraison) :
    def calculer_tarif(self) :
        return 100 + (self.distance * 1.20) + (self.poids_total() * 5) 

# --------------------- test  ---------------------
# Pour 100 km et un colis de 5 kg :
# valeur déclarée de la livraison sécurisée : 2000 DH

if __name__ == '__main__' :
    c1 = Client('C001', 'youssef', '0612345678', 'marrakech')

    standard = Livraison('D001', c1, 'khouribgua', 100)
    standard.ajouter_colis(Colis('P010', 'Livre', 5))

    express = LivraisonExpress('D002', c1, 'Fes', 100)
    express.ajouter_colis(Colis('P011', 'Livre', 5))

    securisee = LivraisonSecurisee('D003', c1, 'casa-blanca', 100, 2000)
    securisee.ajouter_colis(Colis('P012', 'Livre', 5))

    print(standard.calculer_tarif())
    print(express.calculer_tarif())
    print(securisee.calculer_tarif())
    
    # ------------------------------------ EXERCICE 06 ------------------------------------
    list_livraisons = [standard, express, securisee]
    # test de livraison international :
    internationale = LivraisonInternationale('D004', c1, 'Paris', 100)
    internationale.ajouter_colis(Colis('P013', 'Livre', 5))
    list_livraisons.append(internationale)

    montant_total = 0
    for livraison in list_livraisons :
        print(f'reference : {livraison.reference} \ntarif : {livraison.calculer_tarif()} \n')
        montant_total += livraison.calculer_tarif()
    print(f'le prix total est : {montant_total:.2f} DH')
# --------------------- Resul   ts  ---------------------
# 80.0
# 135.0
# 142.5  


# reference : D001 
# tarif : 80.0 

# reference : D002 
# tarif : 135.0 

# reference : D003 
# tarif : 142.5 

# reference : D004 
# tarif : 245.0 

# le prix total est : 602.50 DH