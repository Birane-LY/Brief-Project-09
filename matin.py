from creneau import Creneau
class Matin(Creneau):
    def __init__(self, option):
        # On définit la plage par défaut pour le matin
        super().__init__(option, "08:00 - 12:00")
        self.duree_max = 4

    def choisir_creneau(self, nbre_heure):
        if nbre_heure > self.duree_max:
            # Si ça dépasse, on alerte ou on ajuste
            print(f"Attention: Le créneau Matin est limité à {self.duree_max}h.")
            self.plage_horaire = f"08:00 - {8 + nbre_heure}:00 (Dépassement)"
        else:
            self.plage_horaire = f"08:00 - {8 + nbre_heure}:00"
            
        print(f"Créneau Matin choisi : {self.plage_horaire} ")
