from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

db = SQLAlchemy()

class Team(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    start_time = db.Column(db.DateTime, default=datetime.utcnow)
    end_time = db.Column(db.DateTime, nullable=True)
    current_step = db.Column(db.Integer, default=1)
    last_clue = db.Column(db.Text, default="Recherche de signaux...")
    memo = db.Column(db.Text, default="")
    is_finished = db.Column(db.Boolean, default=False)
    force_count = db.Column(db.Integer, default=0)
    fragments_forced = db.Column(db.Integer, default=0)

    def get_elapsed_seconds(self):
        """Calcule les secondes écoulées sans bug de fuseau horaire"""
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        delta = now - self.start_time
        return int(delta.total_seconds())

    def duration(self):
        delta = (self.end_time or datetime.utcnow()) - self.start_time
        seconds = int(delta.total_seconds())
        return f"{seconds // 60:02d}:{seconds % 60:02d}"
    
class ExternalLog(db.Model):
    __bind_key__ = 'mariadb'
    __tablename__ = 'mqtt_logs' # Remplace par le vrai nom de la table

    id = db.Column(db.Integer, primary_key=True)
    datetime_event = db.Column(db.DateTime)
    technologie = db.Column(db.String(50))
    statut = db.Column(db.String(25))