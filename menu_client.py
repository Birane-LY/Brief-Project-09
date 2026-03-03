from interface import InterfaceUtilisateur
from reservation import Reservation
from datetime import datetime, timedelta
from matin import Matin
from midi import ApresMidi
from soir import Soir
from exception import DatePasseeError, DelaiTropCourtError

class MenuClient(InterfaceUtilisateur):
    def afficher_menu(self):
        while True:
            print(f"\n--- ESPACE CLIENT ({self.user['prenom']}) ---")
            print("1. Voir le Planning (Disponibilités)")
            print("2. Déposer une demande de réservation")
            print("3. Mes réservations (Historique)")
            print("4. Annuler une demande")
            print("0. Déconnexion")
            choix = input("> ")
            match choix:
                case "1":              
                               
                    saisie = input("Entrez la date (ex: 20/05/2026 ou 'demain') : ")
                    try:
                        resa = Reservation(saisie) 
                        self.manager.consulter_planning(resa.date_sql, vue_globale=False)
                    except Exception as e:
                        print(f" {e}")

                case "2": self.faire_demande()
                case "3": self.voir_mes_reservations()
                case "4": self.annuler_reservation()
                case "0": break

    def faire_demande(self):
        
        print("\n" + "="*40)
        print("   NOUVELLE DEMANDE DE RÉSERVATION")
        print("="*40)

        # 1. Sélection de l'objet Créneau 
        objet_creneau = None
        id_creneau = 0
        while True:
            print("\n1. Matin (08h-12h) | 2. Après-Midi (14h-18h) | 3. Soir (19h-23h)")
            co = input("Choisissez votre créneau (1, 2 ou 3) : ")
            match co:
                case "1": 
                    objet_creneau = Matin("Matin")
                    id_creneau = 1; break
                case "2": 
                    objet_creneau = ApresMidi("Après-Midi")
                    id_creneau = 2; break
                case "3": 
                    objet_creneau = Soir("Soir")
                    id_creneau = 3; break
                case _: print("Choix invalide.")

        # 2. Type d'Événement
        types = ['Conférence', 'Cours', 'Ateliers', 'Réunion Administrative', 'Afterworks', 'Soirée', 'Réception', 'Théâtre']
        while True:
            print("\nTypes d'événements :")
            for i, t in enumerate(types, 1): 
                print(f"{i}. {t}")
            
            saisie = input("Numéro : ").strip() 
            if not saisie: 
                continue 
                
            try:
                choix_type = int(saisie)
                if 1 <= choix_type <= len(types):
                    type_selectionne = types[choix_type - 1] 
                    break
                else:
                    print(f" Veuillez choisir un nombre entre 1 et {len(types)}.")
            except ValueError: 
                print(" Erreur : Saisissez un nombre entier.")

        # 3. Description & Date
        description = ""
        while True:
            saisie = input("\nDescription (motif - min 10 car.) : ").strip()
            if len(saisie) >= 10:
                description = saisie
                break
            print(" Merci de fournir un motif un peu plus détaillé (10 caractères réels).")

        while True:
            saisie_utilisateur = input("\nDate de l'évènement (ex: 12/05/2026, 'demain') : ")
            try:
                resa = Reservation(saisie_utilisateur) 
                
                if resa.valider_chronologie(): 
                    break 
            except (DatePasseeError , DelaiTropCourtError) as e:
                print(f" Erreur : {e}")
            except Exception as e:
                print(f" Un problème est survenu : {e}")

        # 4. Nombre d'heures et validation finale
        while True:
            try: 
                nbre_heures = int(input("\nNombre d'heures prévues : "))
                if nbre_heures <= 0:
                    print(" Merci d'entrer un nombre d'heures supérieur à zéro.")
                    continue

                heure_debut = int(input("Heure de début: "))
                plages = {1: range(8, 13), 2: range(14, 19), 3: range(19, 24)}
                if int(heure_debut) not in plages[id_creneau]:
                    print(f" Pour ce créneau, l'heure doit être entre {plages[id_creneau].start}h et {plages[id_creneau].stop-1}h.")
                    continue

                nbre_pers = int(input("Nombre de personnes attendues : "))
                if nbre_pers <= 0:
                    print(" Merci d'entrer un nombre de personnes supérieur à zéro.")
                    continue
                
                objet_creneau.choisir_creneau(nbre_heures)
                break
            except ValueError: 
                print(" Erreur : Vous devez saisir un nombre entier.")
       
        # Récupération de l'ID utilisateur
        id_user = self.user.get('id_utilisateur') or self.user.get('id')

        if not id_user:
            print(" Erreur critique : Impossible de récupérer l'ID de l'utilisateur.")
            return

        # Appel final au manager
        if self.manager.tenter_reservation(
            id_user, id_creneau, resa.date_sql, nbre_heures,
            type_selectionne, description, nbre_pers, heure_debut
        ):
            print("Votre demande est en cours de traitement!")

    def voir_mes_reservations(self):
        query = """
            SELECT r.id_reservation, r.date_reservation, c.option, r.type_evenement, r.statut
            FROM Reservations r
            JOIN Creneaux c ON r.id_creneau = c.id_creneau
            WHERE r.id_utilisateur = %s
            ORDER BY r.date_reservation DESC
        """
        reservations = self.manager.db.fetch_all(query, (self.user['id_utilisateur'],))
        
        print(f"\n--- HISTORIQUE DE {self.user['prenom'].upper()} ---")
        if not reservations:
            print("Aucune réservation trouvée.")
        else:
            for r in reservations:
                print(f"[{r['id_reservation']}] Le {r['date_reservation']} ({r['option']}) - {r['type_evenement']} | Statut: {r['statut']}")

    def annuler_reservation(self):
        self.voir_mes_reservations()
        id_annul = input("\nID de la réservation à annuler : ")
        
        # 1. Récupération de la réservation
        query = "SELECT * FROM Reservations WHERE id_reservation = %s AND id_utilisateur = %s"
        res = self.manager.db.fetch_one(query, (id_annul, self.user['id_utilisateur']))
        
        if not res:
            print(" Réservation introuvable.")
            return

        statut_actuel = res['statut']
        date_event = res['date_reservation']
        maintenant = datetime.now().date()
        limite_annulation = maintenant + timedelta(days=3)

        # 2. Vérification si déjà annulée
        if "Annulé" in statut_actuel:
            print(f" Opération impossible : le statut actuel est déjà '{statut_actuel}'.")
            return

        # 3. Vérification des autres cas
        if statut_actuel == "En attente":
                confirmer = input("Confirmer l'annulation de cette demande ? (O/N) : ").upper()
                if confirmer == "O":
                    query_upd = "UPDATE Reservations SET statut = 'Annulé_Client' WHERE id_reservation = %s"
                    self.manager.db.execute_query(query_upd, (id_annul,))
                    print(" Votre demande d'annulation a été par succès.")

        elif statut_actuel == "Confirmé":
            # Vérification du délai de 72h (3 jours)
            if date_event <= limite_annulation:
                print(" ANNULATION IMPOSSIBLE : Vous êtes à moins de 72h de l'événement.")
                print(" Le créneau reste à votre nom conformément au règlement.")
                return

            print(" ATTENTION : L'annulation d'une séance confirmée entraîne des frais d'acompte.")
            confirmer = input("Confirmez-vous l'annulation avec frais ? (O/N) : ").upper()
            if confirmer == "O":
                query_upd = "UPDATE Reservations SET statut = 'Annulé_Frais_Payes' WHERE id_reservation = %s"
                self.manager.db.execute_query(query_upd, (id_annul,))
                print("  Réservation annulée. Veuillez régulariser l'acompte dans les plus brefs délais.")