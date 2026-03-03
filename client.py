from person import Personne

class Client(Personne):
  def __init__(self, prenom, nom, telephone, email, mot_de_passe):
    super().__init__(prenom, nom, telephone, email, mot_de_passe)

  def inscription(self):
    print(f"Client {self.prenom} {self.nom} inscrit avec succès.")