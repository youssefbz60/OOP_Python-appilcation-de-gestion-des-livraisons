from exo08 import EntrepriseLivraison
import main_functions as app


def afficher_menu() :
    print('\n/=======================================================================\\')
    print('|              APP de Gestion d\'une entreprise de livraison             |')
    print('|=======================================================================|')
    print('| 1. Ajouter un client          | 6. Terminer une livraison             |')
    print('| 2. Ajouter un livreur         | 7. Annuler une livraison              |')
    print('| 3. Ajouter une livraison      | 8. Consulter                          |')
    print('| 4. Rechercher une livraison   | 9. Statistiques                       |')
    print('| 5. Affecter un livreur        | 0. Quitter                            |')
    print('\\=======================================================================/')



def menu(entreprise) :
    while True :
        afficher_menu()
        choix = input('Entrer votre choix : ').strip()

        if choix == '1' :
            app.ajouter_client_app(entreprise)
        elif choix == '2' :
            app.ajouter_livreur_app(entreprise)
        elif choix == '3' :
            app.ajouter_livraison_app(entreprise)
        elif choix == '4' :
            app.rechercher_livraison_app(entreprise)
        elif choix == '5' :
            app.affecter_livreur_app(entreprise)
        elif choix == '6' :
            app.terminer_livraison_app(entreprise)
        elif choix == '7' :
            app.annuler_livraison_app(entreprise)
        elif choix == '8' :
            app.consulter_app(entreprise)
        elif choix == '9' :
            app.statistiques_app(entreprise)
        elif choix == '0' :
            print('au revoir :)')
            break
        else :
            print('choix invalide !\n')


if __name__ == '__main__' :
    entreprise = EntrepriseLivraison("Express Maroc")
    menu(entreprise)