class Colis :
    # 1) # initialisation des champs d'une instance sous quelques conditions 
    def __init__(self, reference, description, poids) :
        # refuse des valeurs indesirables
        if not reference :
            raise ValueError('la reference ne doit pas etre vide')
        if (poids <= 0 or poids > 30) :            
            raise ValueError('le poids doit verifie :  0 < poids <= 30')
        self.reference = reference 
        self.description = description 
        self._poids = poids 
        self._fragile = False

    # 2) application du principi "encapsulation" : comme ca on donner l'acces a l'utilisateur au poids a travers obj.poids 
    @property 
    def poids(self) :
        return self._poids
    @poids.setter
    def poids(self, nouveau_poids) :
        if (nouveau_poids <= 0 or nouveau_poids > 30) :            
            raise ValueError('le poids doit etre entre 0 et 30')
        self._poids = nouveau_poids
    
    # 3) meme chose juste une convention par la communaute des developeur. elle montre que'une modification des _variable peut echoue le programme 
    @property
    def fragile(self) :
        return self._fragile
    def marquer_fragile(self) : # un utilisateur ne peut pas modifier ce champ par obj.fragile=... mais normalement cela peut realiser a travers obj._fragile=...
        self._fragile = True
    
    # 4) affichage des infos d'une instance 
    def __str__(self) :
        return f'reference: {self.reference} - descrition: {self.description} - poids: {self.poids} - fragile: {self.fragile}'
    
# ------------------------ test -------------------------
p1 = Colis("P001", "Ordinateur", 3.5)
p2 = Colis("P002", "Documents", 1)
p1.marquer_fragile()
if __name__ == "__main__":
    print(p1.poids, p1.fragile)
p1.poids = 4.5
if __name__ == "__main__":
    print(p1.poids, p2.fragile)

# ------------------------ resultats -------------------------
# 3.5 True
# 4.5 False



