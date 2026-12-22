class Client :
    def __init__(self, id, nom, telephone, ville) :
        self.id = id
        self.nom = nom 
        self.telephone = telephone 
        self.ville = ville

    def modifier_telephone(self, nouveau_num) :
        if self.telephone and nouveau_num :  # le client doit avoir deja un numero pour le remplace et aussi un nouveau numero valid
            self.telephone = nouveau_num
        else :
            return None
        
    def __str__(self):
        return f'{self.id} - {self.nom} - {self.telephone} - {self.ville}'
    
                
# ------------------------ test -------------------------
c1 = Client("C001", "Ahmed", "0612345678", "Rabat")
c2 = Client("C002", "Sara", "0623456789", "Casablanca")
c3 = Client("C003", "Omar", "0634567890", "Fès")
c1.modifier_telephone("0699999999")

if __name__ == "__main__":
    print(c1)
    print(c2)

# ------------------------ resultats ------------------------
# C001 - Ahmed - 0699999999 - Rabat
# C002 - Sara - 0623456789 - Casablanca

