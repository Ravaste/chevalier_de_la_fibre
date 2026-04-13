#!/bin/bash

# --- CONFIGURATION ---
DB_USER="root"
DB_PASS="ton_mot_de_passe" # <--- METS TON MOT DE PASSE ICI
DB_NAME="sae_knight_logs"
TABLE_NAME="logs_recepteur"

echo "--- [ INITIALISATION MARIADB ] ---"

# 1. Création de la Base de Données
mysql -u$DB_USER -p$DB_PASS -e "CREATE DATABASE IF NOT EXISTS $DB_NAME;"

# 2. Création de la Table (exactement comme ton exemple)
mysql -u$DB_USER -p$DB_PASS $DB_NAME -e "
CREATE TABLE IF NOT EXISTS $TABLE_NAME (
    id INT AUTO_INCREMENT PRIMARY KEY,
    datetime_event DATETIME NOT NULL,
    technologie VARCHAR(50) NOT NULL,
    statut VARCHAR(25) NOT NULL
);"

echo "--- [ INJECTION DES DONNÉES DE TEST ] ---"

# 3. Insertion des valeurs de test
# On utilise NOW() pour certains et des dates fixes pour d'autres
mysql -u$DB_USER -p$DB_PASS $DB_NAME -e "
INSERT INTO $TABLE_NAME (datetime_event, technologie, statut) VALUES 
('2026-01-14 16:13:07', 'LORA', 'en_cours'),
('2026-01-14 16:27:33', 'LORA', 'en_cours'),
('2026-01-15 11:00:37', 'Wifi', 'en_cours'),
('2026-01-15 11:31:34', 'Wifi', 'en_cours'),
(NOW(), 'HACK RF', 'succes'),
(NOW(), 'ROBOT BLE', 'erreur');
"

echo "--- [ OPÉRATION TERMINÉE ] ---"
echo "Base de données : $DB_NAME"
echo "Table : $TABLE_NAME"
