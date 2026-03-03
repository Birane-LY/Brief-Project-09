import dateparser
from datetime import datetime
from exception import DatePasseeError, DelaiTropCourtError, DateInvalideError

class Reservation:
    def __init__(self, saisie):
        self.saisie = saisie
        
        res = dateparser.parse(
            self.saisie, 
            languages=['fr'],
            settings={
                'DATE_ORDER': 'DMY'
            }
        )
        
        if res is None:
            raise DateInvalideError(f"Format '{saisie}' inconnu.")
        
        self.date_objet = res.date()
        self.date_sql = self.date_objet.strftime("%Y-%m-%d")

    def valider_chronologie(self):
        aujourd_hui = datetime.now().date()

        if self.date_objet < aujourd_hui:
            raise DatePasseeError("Désolé, on ne peut pas réserver pour une date passée.")
        if self.date_objet == aujourd_hui:
            raise DelaiTropCourtError("Pour des raisons de logistique, les réservations doivent être faites au moins 24h à l'avance.")
        
        return True