from interface import InterfaceUtilisateur
from reservation import Reservation  

class MenuPersonnel(InterfaceUtilisateur):
    def afficher_menu(self):
        while True:
            print("\n" + "="*30)
            print("--- ESPACE PERSONNEL (Vue Logistique) ---")
            print("1. Consulter le planning complet")
            print("2. Voir les détails des demandes en attente")
            print("0. Déconnexion")
            print("="*30)
            
            choix = input("> ").strip()

            match choix:
                case "1":
                    saisie = input("Date (JJ/MM/AAAA ou 'demain') : ")
                    try:
                        resa = Reservation(saisie) 
                        self.manager.consulter_planning(resa.date_sql, vue_globale=True)
                    except Exception as e:
                        print(f" Format de date incorrect : {e}")

                case "2":
                    self.afficher_details_attente()

                case "0":
                    print("Déconnexion de l'espace personnel...")
                    break

                case _:
                    print(" Choix non valide, réessayez.")

    def afficher_details_attente(self):
        """Affiche les infos détaillées pour la préparation de la salle"""
        query = """
            SELECT r.id_reservation, r.date_reservation, c.option, 
                   r.type_evenement, r.description, r.nombre_personnes, u.prenom, u.nom
            FROM Reservations r
            JOIN Creneaux c ON r.id_creneau = c.id_creneau
            JOIN Utilisateurs u ON r.id_utilisateur = u.id_utilisateur
            WHERE r.statut = 'En attente'
            ORDER BY r.date_reservation ASC
        """
        demandes = self.manager.db.fetch_all(query)
        
        print("\n" + "-"*50)
        print(" LISTE DES PRÉPARATIONS LOGISTIQUES")
        print("-"*50)
        
        if not demandes:
            print("Aucune demande en attente à préparer.")
        else:
            for d in demandes:
                print(f"ID: {d['id_reservation']} | Date: {d['date_reservation']} | {d['option']}")
                print(f"Événement : {d['type_evenement']} (Client: {d['prenom']} {d['nom']})")
                print(f"Public prévu : {d['nombre_personnes']} personnes")
                print(f"Note technique : {d['description']}")
                print("-" * 30)