from creneau import Creneau

class ApresMidi(Creneau):
    def __init__(self, option):
        # On définit la plage par défaut pour l'après-midi (14h - 18h)
        super().__init__(option, "14:00 - 18:00")
        self.heure_debut = 14
        self.duree_max = 4

    def choisir_creneau(self, nbre_heure):
        if nbre_heure > self.duree_max:
            # Si ça dépasse 18h, on alerte pour la répercussion sur le créneau 'Soir'
            print(f"Attention: Le créneau Après-Midi est limité à {self.duree_max}h.")
            self.plage_horaire = f"14:00 - {self.heure_debut + nbre_heure}:00 (Dépassement Soir)"
        else:
            self.plage_horaire = f"14:00 - {self.heure_debut + nbre_heure}:00"
            
        print(f"Créneau Après-Midi choisi : {self.plage_horaire} ")
