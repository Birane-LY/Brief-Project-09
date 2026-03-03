from creneau import Creneau

class Soir(Creneau):
    def __init__(self, option):
        # On définit la plage par défaut pour le soir (19h - 23h)
        super().__init__(option, "19:00 - 23:00")
        self.heure_debut = 19
        self.duree_max = 4

    def choisir_creneau(self, nbre_heure):
        heure_fin_calculee = self.heure_debut + nbre_heure
        if nbre_heure > self.duree_max:
            print(f"Attention: Le créneau Soir dépasse la fermeture habituelle ({self.duree_max}h).")
            self.plage_horaire = f"19:00 - {heure_fin_calculee:02d}:00 (Fermeture Tardive)"
        else:
            self.plage_horaire = f"19:00 - {heure_fin_calculee:02d}:00"
            
        print(f"Créneau Soir choisi : {self.plage_horaire} ")
