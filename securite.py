from datetime import datetime
import bcrypt
import re

class Security:
    @staticmethod
    def valider_email(email):
        pattern = r'^[a-zA-Z0-9._%+-]+@(gmail|simplon|outlook|hotmail|yahoo|orange)\.(com|sn|co)$'
        return bool(re.match(pattern, email.lower()))

    @staticmethod
    def hash_pwd(password):
        salt = bcrypt.gensalt(rounds=12)
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    @staticmethod
    def verifier_pwd(password, hashed):
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
