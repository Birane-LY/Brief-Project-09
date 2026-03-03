from abc import ABC

class Personne(ABC):
  def __init__(self,prenom,nom,telephone,email,mot_de_passe):
    self.prenom = prenom
    self.nom = nom
    self.telephone = telephone
    self.email = email
    self.mot_de_passe = mot_de_passe

