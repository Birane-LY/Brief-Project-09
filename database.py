import mysql.connector

class DatabaseManager:
    def __init__(self, config):
        try:
            # On déballe le dictionnaire config avec **
            self.connection = mysql.connector.connect(**config)
            self.cursor = self.connection.cursor(dictionary=True) 
            print("Connexion à la base de données réussie.")
        except mysql.connector.Error as err:
            print(f"ERREUR CRITIQUE : Impossible de se connecter à MySQL : {err}")
            raise err

    def execute_query(self, query, params=None):
        """Pour les INSERT, UPDATE, DELETE"""
        self.cursor.execute(query, params or ())
        self.connection.commit()
        return self.cursor

    def fetch_all(self, query, params=None):
        """Pour récupérer plusieurs lignes (ex: liste des livres)"""
        self.cursor.execute(query, params or ())
        return self.cursor.fetchall()

    def fetch_one(self, query, params=None):
        """Pour récupérer une seule ligne (ex: trouver un adhérent)"""
        self.cursor.execute(query, params or ())
        return self.cursor.fetchone()

    def close(self):
        """Pour fermer proprement la session"""
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()