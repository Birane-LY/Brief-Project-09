from abc import ABC, abstractmethod

class InterfaceUtilisateur(ABC):
    def __init__(self, user, manager):
        self.user = user
        self.manager = manager
        

    @abstractmethod
    def afficher_menu(self):
        pass