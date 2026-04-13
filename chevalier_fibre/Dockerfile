# On utilise Python 3.12 (vu dans ton pycache)
FROM python:3.12-slim

# On crée un utilisateur système pour ne pas être root
RUN useradd -m beber_user
WORKDIR /home/beber_user

# On copie les dépendances et on les installe
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# On copie tout le reste du code
COPY . .

# On donne les droits sur les dossiers de la base SQLite
# SQLite écrit des fichiers temporaires, il faut que l'user ait les droits sur le DOSSIER
RUN chown -R beber_user:beber_user /home/beber_user/app/instance /home/beber_user/instance

# On passe sur l'utilisateur limité
USER beber_user

# On lance l'app avec Gunicorn (run:app signifie : fichier run.py, objet app)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "run:app"]
