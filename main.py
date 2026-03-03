from auth import AuthSystem
from menu_admin import MenuAdmin
from menu_client import MenuClient
from menu_personnel import MenuPersonnel
from planning import PlanningManager

class App:
    def __init__(self):
        # Initialisation du système d'auth et du manager de BDD
        self.auth = AuthSystem()
        self.db = self.auth.db
        self.manager = PlanningManager(self.db)

    def lancer(self):
        """Boucle principale de l'application."""
        while True:
            # 1. Étape d'authentification
            self.auth.executer()
            
            # 2. Une fois connecté, on récupère l'utilisateur
            user = self.auth.current_user
            
            if user:
                # 3. On lance le menu selon le rôle
                self.ouvrir_session(user)
                
                # 4. Après déconnexion du menu, on remet l'user à None
                self.auth.current_user = None

    def ouvrir_session(self, user):
        role = user.get('role')

        match role:
            case "Admin":
                menu = MenuAdmin(user, self.manager) 
            case "Agent":
                menu = MenuPersonnel(user, self.manager)
            case "client":
                menu = MenuClient(user, self.manager)
            
        if menu:
            menu.afficher_menu()
if __name__ == "__main__":
    app = App()
    app.lancer()