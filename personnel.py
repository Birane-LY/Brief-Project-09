from person import Personne

class Personnel(Personne):
  def __init__(self, prenom, nom, telephone, email, mot_de_passe,id_role):
    super().__init__(prenom, nom, telephone, email, mot_de_passe)
    self.id_role = id_role