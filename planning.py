import csv
import pandas as pd
from tabulate import tabulate
class PlanningManager:
    def __init__(self, db_manager):
        self.db = db_manager

    def consulter_planning(self, date_cible, vue_globale=True):
        """
        Affiche le planning du Centre Douta Seck pour une date donnée.
        vue_globale=True  : Affiche TOUT (Libre et Pris)
        vue_globale=False : Affiche uniquement les DISPONIBILITÉS
        """
        print(f"\n--- PLANNING DU {date_cible} ---")
        query_creneaux = "SELECT * FROM Creneaux"
        tous_les_creneaux = self.db.fetch_all(query_creneaux)

        for data in tous_les_creneaux:
            statut_actuel = self._verifier_statut_reel(date_cible, data['id_creneau'])
            if vue_globale or statut_actuel == "[LIBRE]":
                print(f"[{data['option']}] : {statut_actuel}")

    def _verifier_statut_reel(self, date_query, id_creneau):
        # 1. Vérifier si le créneau actuel est PRIS
        query = """
            SELECT statut FROM Reservations 
            WHERE date_reservation = %s AND id_creneau = %s 
            AND statut IN ('Confirmé', 'En attente')
            LIMIT 1
        """
        res_actuel = self.db.fetch_one(query, (date_query, id_creneau))
        if res_actuel:
            return f"PRIS ({res_actuel['statut']})"

        # 2. Vérifier si le créneau précédent DÉBORDE
        if id_creneau in [2, 3]: 
            id_prec = id_creneau - 1
            query_prec = """
                SELECT nombre_heures FROM Reservations 
                WHERE date_reservation = %s AND id_creneau = %s 
                AND statut IN ('Confirmé', 'En attente')
                LIMIT 1
            """
            res_prec = self.db.fetch_one(query_prec, (date_query, id_prec))
            
            if res_prec:
                h_debut_prec = 8 if id_creneau == 2 else 14
                h_fin_reelle = h_debut_prec + res_prec['nombre_heures'] + 1 
                h_debut_theorique = 14 if id_creneau == 2 else 19
                if h_fin_reelle > h_debut_theorique:
                    return f"[LIBRE À PARTIR DE {h_fin_reelle}h00]"

        return "[LIBRE]"

    def tenter_reservation(self, id_utilisateur, id_creneau, date_voulue,heure_debut,
                           type_event, description, nbre_pers):
        statut_visuel = self._verifier_statut_reel(date_voulue, id_creneau)
        
        if "PRIS" in statut_visuel :
            print(f" Impossible : ce créneau est déjà {statut_visuel}.")
            return False
        
        if "LIBRE À PARTIR DE" in statut_visuel:
            heure_dispo = int(''.join(filter(str.isdigit, statut_visuel)))
            if int(heure_debut) < heure_dispo:
                    print(f" Attention : La salle n'est libre qu'à partir de {heure_dispo}h.")
                    choix = input("Confirmez-vous la réservation avec ce décalage ? (O/N) : ").upper()
                    if choix != "O": return False
                    heure_debut = heure_dispo 

        # 3. Insertion SQL
        query_insert = """
            INSERT INTO Reservations 
            (date_reservation, id_creneau, id_utilisateur, nombre_heures, 
             type_evenement, description, nombre_personnes, statut, heure_debut)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'En attente', %s)
        """
        valeurs = (date_voulue, id_creneau, id_utilisateur,
                   type_event, description, nbre_pers, heure_debut)
        self.db.execute_query(query_insert, valeurs)
        return True
  
    
    def valider_reservation_admin(self, id_reservation_a_valider, date_res, id_creneau):
        """
        L'admin choisit une réservation à confirmer. 
        Toutes les autres sur le même créneau/date passent en 'Refusé'.
        """
        # 1. Confirmer la réservation choisie
        query_confirm = "UPDATE Reservations SET statut = 'Confirmé' WHERE id_reservation = %s"
        self.db.execute_query(query_confirm, (id_reservation_a_valider,))

        # 2. Refuser automatiquement toutes les autres demandes en attente pour ce créneau
        query_refuse_others = """
            UPDATE Reservations 
            SET statut = 'Refusé' 
            WHERE date_reservation = %s 
            AND id_creneau = %s 
            AND statut = 'En attente' 
            AND id_reservation != %s
        """
        self.db.execute_query(query_refuse_others, (date_res, id_creneau, id_reservation_a_valider))
        
        print(f"Réservation {id_reservation_a_valider} confirmée.")

    

    def exporter_csv(self, date_cible):
        query = """
            SELECT r.date_reservation, c.option, u.prenom, u.nom, r.type_evenement 
            FROM Reservations r
            JOIN Creneaux c ON r.id_creneau = c.id_creneau
            JOIN Utilisateurs u ON r.id_utilisateur = u.id_utilisateur
            WHERE r.date_reservation = %s AND r.statut = 'Confirmé'
        """
        donnees = self.db.fetch_all(query, (date_cible,))
        filename = f"planning_{date_cible}.csv"
        
        # 1. Création du CSV
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Creneau', 'Prenom', 'Nom', 'Motif'])
            
            for ligne in donnees:
                # On suppose que chaque 'ligne' est un dictionnaire ou un tuple
                writer.writerow(ligne.values() if isinstance(ligne, dict) else ligne)

        print(f"\n Export réussi : {filename}\n")

        # 2. Lecture et affichage attractif
        try:
            df = pd.read_csv(filename)
            if 'Prenom' in df.columns and 'Nom' in df.columns:
                df['Responsable'] = df['Prenom'] + " " + df['Nom']
                df = df[['Date', 'Creneau', 'Responsable', 'Motif']]

            # Affichage avec tabulate
            print(tabulate(df, headers='keys', tablefmt='fancy_grid', showindex=False))
            
        except Exception as e:
            print(f"Erreur lors de l'affichage : {e}")