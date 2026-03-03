from abc import ABC, abstractmethod
class Creneau(ABC):
  def __init__(self, option, plage_horaire):
    self.option = option
    self.plage_horaire = plage_horaire

  @abstractmethod
  def choisir_creneau(self):
    pass
  