from interface import InterfaceUtilisateur
from reservation import Reservation 

class MenuAdmin(InterfaceUtilisateur):
    """
    Interface dédiée à l'Administrateur.
    Hérite de InterfaceUtilisateur pour accéder à self.manager et self.user.
    """

    def afficher_menu(self):
        while True:
            print("\n" + "="*40)
            print(f"  PANNEAU ADMIN ")
            print("="*40)
            print("1. Consulter le planning (Vue Globale)")
            print("2. Gérer les demandes en attente ")
            print("3. Voir l'historique des annulations/frais")
            print("4. Exporter le planning du jour (CSV)")
            print("0. Déconnexion")
            print("="*40)
            
            choix = input("> ").strip()

            match choix:
                case "1":
                    self.consulter_planning()
                case "2":
                    self.gerer_demandes()
                case "3":
                    self.voir_annulations()
                case "4":
                    saisie = input("Date à exporter (ex: aujourd'hui, 20/05/2026) : ")
                    try:
                        resa = Reservation(saisie)
                        
                        self.manager.exporter_csv(resa.date_sql)
                    except Exception as e:
                        print(f"Erreur : {e}")
                case "0":
                    print(" Déconnexion de l'espace administrateur.")
                    break
                case _:
                    print(" Choix invalide. Veuillez saisir 0, 1, 2 ou 3.")

    def consulter_planning(self):
        """Affiche l'état des créneaux pour une date précise avec parsing intelligent."""
        saisie = input("\nDate à consulter (ex: 20/05/2026, 'aujourd'hui', 'lundi') : ")
        
        try:
            resa = Reservation(saisie)
            self.manager.consulter_planning(resa.date_sql, vue_globale=True)
            
        except Exception as e:
            print(f" Erreur : Format de date non reconnu ou invalide.")

    def gerer_demandes(self):
        """Affiche les demandes en attente et permet de valider l'élu."""
        print("\n--- RÉSERVATIONS EN ATTENTE DE VALIDATION ---")
        
        # On récupère les demandes 'En attente' via la BDD
        query = """
            SELECT 
                r.id_reservation, 
                r.date_reservation, 
                c.option, 
                u.prenom, 
                u.nom, 
                r.type_evenement,
                r.nombre_heures
            FROM Reservations r
            JOIN Creneaux c ON r.id_creneau = c.id_creneau
            JOIN Utilisateurs u ON r.id_utilisateur = u.id_utilisateur
            WHERE r.statut = 'En attente'
            ORDER BY r.date_reservation ASC
        """
        attentes = self.manager.db.fetch_all(query)

        if not attentes:
            print(" Aucune demande en attente pour le moment.")
            return

        # Affichage de la liste
        for a in attentes:
            print(f"ID:[{a['id_reservation']}] | Date:{a['date_reservation']} | {a['option']} | {a['nombre_heures']}| Client: {a['prenom']} {a['nom']} ({a['type_evenement']})")

        print("\n--- ACTIONS POSSIBLES ---")
        print("Taper l'ID pour VALIDER ")
        print("Taper 'R' + ID pour REFUSER (ex: R12)")
        print("Taper 0 pour annuler et revenir au menu")
        
        reponse = input("\nVotre décision : ").strip().upper()

        match reponse:
            case "0":
                return
            
            # Cas où l'admin veut refuser spécifiquement 
            case s if s.startswith("R"):
                id_refus = s[1:]
                if id_refus.isdigit():
                    query_refus = "UPDATE Reservations SET statut = 'Refusé' WHERE id_reservation = %s"
                    self.manager.db.execute_query(query_refus, (id_refus,))
                    print(f" La réservation {id_refus} a été refusée.")
                else:
                    print(" ID de refus invalide.")

            # Cas où l'admin valide un ID 
            case s if s.isdigit():
                res = self.manager.db.fetch_one("SELECT * FROM Reservations WHERE id_reservation = %s", (s,))
                if res:
                    self.manager.valider_reservation_admin(s, res['date_reservation'], res['id_creneau'])
                    print(f" Réservation {s} CONFIRMÉE avec succès.")
                else:
                    print(" ID de réservation introuvable.")

            case _:
                print(" Commande non reconnue.")

    def voir_annulations(self):
        """Affiche les réservations annulées (pour le suivi des acomptes)."""
        query = """
            SELECT r.id_reservation, r.date_reservation, u.nom, r.statut
            FROM Reservations r
            JOIN Utilisateurs u ON r.id_utilisateur = u.id_utilisateur
            WHERE r.statut LIKE 'Annulé%' 
        """
        annulations = self.manager.db.fetch_all(query)
        
        print("\n--- HISTORIQUE DES ANNULATIONS (Suivi Acomptes) ---")
        if not annulations:
            print("Aucune annulation enregistrée.")
        else:
            for ann in annulations:
                print(f"ID:{ann['id_reservation']} | Date:{ann['date_reservation']} | Client:{ann['nom']} | État:{ann['statut']}")