# Utiliser une image légère de Python
FROM python:3.12-slim

# Définir le répertoire de travail dans le conteneur
WORKDIR /app

# Copier tous les fichiers de ton projet dans le conteneur
COPY . /app

# Installer les dépendances si requirements.txt existe
RUN pip install --no-cache-dir -r requirements.txt || echo "Pas de requirements.txt"

# Exposer le port utilisé par ton serveur
EXPOSE 5000

# Lancer le serveur
CMD ["python", "serveur.py"]
