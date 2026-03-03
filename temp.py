import mysql.connector
import bcrypt

def initialiser_personnel_complet():
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Birane_2024!",
            database="DOUTA_SECK_DB"
        )
        cursor = db.cursor()

        # Format : (prenom, nom, telephone, email, mdp_en_clair, id_role)
        # Roles : 1=Admin, 2=Agent, 3=Technicien
        personnel_data = [
            ('Abdoulaye', 'Diop', '771234567', 'a.diop.ds@gmail.com', 'DoutaAdmin#2024', 1), # ADMIN UNIQUE
            ('Fatou', 'Ndiaye', '772345678', 'f.ndiaye.ds@gmail.com', 'FatouAgent!99', 2),
            ('Moussa', 'Fall', '773456789', 'm.fall.ds@gmail.com', 'MoussaPass*88', 2),
            ('Aminata', 'Gueye', '774567890', 'a.gueye.ds@gmail.com', 'AmiGueye@77', 2),
            ('Samba', 'Diallo', '775678901', 's.diallo.ds@gmail.com', 'SambaPullo#05', 2),
            ('Coumba', 'Sow', '776789012', 'c.sow.ds@gmail.com', 'CoumbaSow_221', 2),
            ('Ibrahima', 'Seck', '777890123', 'i.seck.ds@gmail.com', 'IbraSeck*123', 2),
            ('Mariama', 'Ba', '778901234', 'm.ba.ds@gmail.com', 'MariamaBa_Dakar', 2),
            ('Ousmane', 'Faye', '779012345', 'o.faye.ds@gmail.com', 'OusmaneFaye#09', 2),
            ('Aissatou', 'Sarr', '781234567', 'a.sarr.ds@gmail.com', 'AissatouSarr!10', 2),
            ('Cheikh', 'Niang', '782345678', 'c.niang.ds@gmail.com', 'CheikhNiang*11', 2),
            ('Khadidiatou', 'Diagne', '783456789', 'k.diagne.ds@gmail.com', 'KhadiDiagne#12', 2),
            ('Babacar', 'Mbaye', '784567890', 'b.mbaye.ds@gmail.com', 'BabaMbaye@13', 2),
            ('Ndeye', 'Thiam', '785678901', 'n.thiam.ds@gmail.com', 'NdeyeThiam!14', 2),
            ('Modou', 'Dieng', '786789012', 'm.dieng.ds@gmail.com', 'ModouDieng*15', 2),
            ('Penda', 'Cisse', '787890123', 'p.cisse.ds@gmail.com', 'PendaClean#16', 3), 
            ('Boubacar', 'Sy', '788901234', 'b.sy.ds@gmail.com', 'BoubaClean!17', 3),     
            ('Awa', 'Sall', '789012345', 'a.sall.ds@gmail.com', 'AwaClean*18', 3),         
            ('Omar', 'Sene', '701234567', 'o.sene.ds@gmail.com', 'OmarClean@19', 3),       
        ]

        for p in personnel_data:
            prenom, nom, tel, email, mdp_clair, id_role = p
            
            # Hachage du mot de passe (bcrypt utilise des bytes)
            pwd_hash = bcrypt.hashpw(mdp_clair.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            sql = """INSERT INTO Personnels (prenom, nom, telephone, email, mot_de_passe, id_role) 
                     VALUES (%s, %s, %s, %s, %s, %s)"""
            
            cursor.execute(sql, (prenom, nom, tel, email, pwd_hash, id_role))

        db.commit()
        print(f" {len(personnel_data)} membres du personnel ajoutés avec succès !")

    except mysql.connector.Error as err:
        print(f"Erreur SQL : {err}")
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()

#initialiser_personnel_complet()