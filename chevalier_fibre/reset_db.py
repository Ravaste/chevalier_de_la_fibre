import os
from app import create_app, db
from app.models import Team

def reset_database():
    app = create_app()
    
    # Chemin vers la base de données
    db_path = os.path.join(app.instance_path, 'game.db')
    
    # On supprime l'ancienne base pour repartir de zéro si elle existe
    if os.path.exists(db_path):
        os.remove(db_path)
        print("🗑️ Ancienne base de données supprimée.")

    with app.app_context():
        # Création des tables basées sur app/models.py
        db.create_all()
        print(f"✅ Nouvelle base de données créée avec succès dans : {db_path}")
        
        # Optionnel : Ajout d'une équipe de test
        test_team = Team(name="Osiris")
        db.session.add(test_team)
        db.session.commit()
        print("🚀 Équipe de test 'Osiris' ajoutée.")

if __name__ == "__main__":
    reset_database()