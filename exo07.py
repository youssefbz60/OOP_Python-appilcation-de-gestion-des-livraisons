class NotificationSMS :
    def envoyer(self, destinataire, message) :
        print(f'SMS vers {destinataire} : {message}')
        
class NotificationEmail :
    def envoyer(self, destinataire, message) :
        print(f'Email vers {destinataire} : {message}')
        
class NotificationWhatsApp :
    def envoyer(self, destinataire, message) :
            print(f'WhatsApp vers {destinataire} : {message}')

def notifier(service, destinataire, message) :
    service.envoyer(destinataire, message)
        
# ------------------------ test ------------------------
if __name__ == '__main__' :
    sms = NotificationSMS()
    email = NotificationEmail()
    whatsapp = NotificationWhatsApp()
    notifier(sms, "0612345678", "Votre colis est livré.")
    notifier(email, "client@example.com", "Votre colis est livré.")
    notifier(whatsapp, "0726389412", "Votre colis est livré.")

    class test :
        pass
    try :
        notifier(test(), "0600000000", "Salut")
    except Exception as e :
        print(f'Erreur : {e}')
        
# ------------------------ results ------------------------
# SMS vers 0612345678 : Votre colis est livré.
# Email vers client@example.com : Votre colis est livré.
# WhatsApp vers 0726389412 : Votre colis est livré.
# Erreur : 'test' object has no attribute 'envoyer'
