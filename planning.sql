SET FOREIGN_KEY_CHECKS = 0;

-- 1. Table Utilisateurs (Les Clients)
CREATE TABLE Utilisateurs (
  id_utilisateur INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  prenom VARCHAR(255) NOT NULL,
  nom VARCHAR(255) NOT NULL,
  telephone VARCHAR(20) NOT NULL UNIQUE,
  email VARCHAR(55) NOT NULL UNIQUE,
  mot_de_passe VARCHAR(255) NOT NULL,
  role VARCHAR(20) DEFAULT 'client' 
);

-- 2. Table Creneaux
CREATE TABLE Creneaux (
  id_creneau INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  `option` ENUM('Matin', 'Après-Midi', 'Soir') NOT NULL
);

-- 3. Table Roles (Personnel)
CREATE TABLE Roles (
  id_role INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  role ENUM('Admin', 'Agent', 'Technicien de Surface')
);

-- 4. Table Personnels
CREATE TABLE Personnels (
  id_personnel INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  prenom VARCHAR(255) NOT NULL,
  nom VARCHAR(255) NOT NULL,
  email VARCHAR(55) NOT NULL UNIQUE,
  mot_de_passe VARCHAR(255) NOT NULL, 
  id_role INT,
  FOREIGN KEY(id_role) REFERENCES Roles(id_role)
);

-- 5. Table Reservations (LE COEUR DU SYSTÈME)
CREATE TABLE Reservations (
  id_reservation INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  date_reservation DATE NOT NULL,
  id_creneau INT NOT NULL,
  id_utilisateur INT NOT NULL, 
  type_evenement VARCHAR(100), 
  description TEXT, 
  nombre_personnes INT, 
  nombre_heures INT NOT NULL,
  id_personnel INT, 
  statut ENUM('En attente', 'Confirmé', 'Refusé', 'Annulé_Frais_Payes') DEFAULT 'En attente',
  
  FOREIGN KEY(id_creneau) REFERENCES Creneaux(id_creneau),
  FOREIGN KEY(id_utilisateur) REFERENCES Utilisateurs(id_utilisateur),
  FOREIGN KEY(id_personnel) REFERENCES Personnels(id_personnel)
);

SET FOREIGN_KEY_CHECKS = 1;

INSERT INTO Creneaux (`option`) VALUES ('Matin'), ('Après-Midi'), ('Soir');
INSERT INTO Roles (role) VALUES ('Admin'), ('Agent'), ('Technicien de Surface');
