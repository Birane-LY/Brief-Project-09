from data import config
from database import DatabaseManager
from securite import Security

class AuthSystem:
    def __init__(self):
        self.db = DatabaseManager(config)
        self.current_user = None

    def executer(self):
        while True:        
            print("\n=== AUTHENTIFICATION ===")
            print("1. Se connecter | 2. S'inscrire | 0. Quitter")
            choix = input("Choix : ")
            match choix:
                case "1":
                    if self.se_connecter():
                        print(f"Bienvenue {self.current_user['prenom']} !")
                        return self.current_user
                    else:
                        print("Email ou mot de passe incorrect.")
                case "2": self.inscrire()
                case "0":
                    print("Fermeture du programme...")
                    exit()
                case _: print("Choix invalide.")       

    def inscrire(self):
        # 1. Validation Prénom
        while True:
            prenom = input("Prénom : ").title().strip()
            if prenom.replace("-", "").isalpha() and len(prenom) >= 2:
                break
            print("Le prénom doit contenir uniquement des lettres (min 2).")
        # 2. Validation Nom
        while True:
            nom = input("Nom : ").upper().strip()
            if nom.replace("-", "").replace(" ", "").isalpha() and len(nom) >= 2:
                break
                
            print("Le nom doit contenir uniquement des lettres, espaces ou tirets (min 2).")
        # 3. Validation Téléphone
        while True:
            tel = input("Téléphone: ")
            pre = ['33', '70', '71', '75', '76', '77', '78']
            if len(tel) == 9 and tel.isdigit() and tel[:2] in pre:
                break
            print("Numéro de téléphone invalide .")
        # 4. Validation Email
        while True:
            email = input("Email : ").lower().strip()
            if Security.valider_email(email):
                break
            print("Format d'email invalide.")

        # 5. Validation Mot de passe et Insertion
        # --- MOT DE PASSE ---
        while True:
            mdp = input("Mot de passe (8+ car.) : ")
            if len(mdp) < 8:
                print(" Le mot de passe doit contenir au moins 8 caractères.")
                continue
            
            confirm = input("Confirmez votre mot de passe : ")
            if mdp != confirm:
                print(" Les mots de passe ne correspondent pas.")
                continue
            
            # Si on arrive ici, le mot de passe est bon
            mdp_hash = Security.hash_pwd(mdp)
            break

        # --- INSERTION FINALE  ---
        query_u = """
            INSERT INTO Utilisateurs (prenom, nom, telephone, email, mot_de_passe) 
            VALUES (%s, %s, %s, %s, %s)
        """
        try:
            self.db.execute_query(query_u, (prenom, nom, tel, email, mdp_hash))
            print("\n Compte créé avec succès !")
            return self.executer()
        except Exception as e:
            print(f" Erreur lors de la création du compte : {e}")


    def se_connecter(self):
        email = input("\nEmail : ").strip().lower()
        mdp = input("Mot de passe : ")
        
        # Cette requête cherche dans les deux tables et unifie le résultat
        # On récupère 'client' par défaut pour les utilisateurs, 
        # et le libellé du rôle pour le personnel.
        query = """
            SELECT id_utilisateur , prenom, nom, email, mot_de_passe,  'client' as role 
            FROM Utilisateurs WHERE email = %s
            UNION
            SELECT p.id_personnel , p.prenom, p.nom, p.email, p.mot_de_passe , r.role 
            FROM Personnels p
            JOIN Roles r ON p.id_role = r.id_role
            WHERE p.email = %s
        """
        
        user = self.db.fetch_one(query, (email, email))

        if user and Security.verifier_pwd(mdp, user['mot_de_passe']):
            self.current_user = user
            return True
            
        return False

