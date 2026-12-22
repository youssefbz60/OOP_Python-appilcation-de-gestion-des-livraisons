class Livreur :
    # attribut de classe c'est un compteur commun
    nombre_livreurs = 0
    def __init__(self, id, nom) :
        self.id = id 
        self.nom = nom
        self.disponible = True
        self.nombre_livraison = 0 # nombre de livraison effectuer par un livreur
        Livreur.nombre_livreurs += 1

    def affecter(self) :
        if not self.disponible :
            return False 
        else :
            self.disponible = False 
            return True 

    def terminer_livraison(self) :
        if not self.disponible :
            self.disponible = True
            self.nombre_livraison += 1
            return True
        else :
            return False

    @classmethod # accessible par la class (livreur)
    def get_nombre_livreurs(cls) :
        return cls.nombre_livreurs

# ------------------------ test -------------------------
l1 = Livreur("L001", "Omar")
l2 = Livreur("L002", "Youssef")
l3 = Livreur("L003", "Salma")
if __name__ == "__main__":
    print(Livreur.get_nombre_livreurs())
    print(l1.affecter(), l1.affecter())
l1.terminer_livraison()
if __name__ == "__main__":
    print(l1.disponible, l1.nombre_livraison, l2.nombre_livraison)


# ------------------------ resultats -------------------------
# 3
# True False
# True 1 0

