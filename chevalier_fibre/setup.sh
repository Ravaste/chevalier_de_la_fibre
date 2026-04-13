#!/bin/bash
echo "--- Création du venv ---"
python3 -m venv venv
source venv/bin/activate

echo "--- Installation des modules ---"
pip install --upgrade pip
pip install -r requirements.txt

echo "--- Création des dossiers ---"
mkdir -p app/blueprints/main app/blueprints/admin app/static/css app/static/js app/templates/main app/templates/admin

echo "--- Initialisation de la base de données SQL ---"
python init_db.py

echo "--- Terminé ! ---"    