# Gestionnaire de Tâches Partagé

Projet RSI2 – Atelier POO et DevOps  
Ce projet permet à plusieurs clients de gérer une liste de tâches partagée via un serveur Python. Il inclut la conteneurisation avec Docker.



## Architecture du projet

### Côté serveur
- **Classe `Tache`** : attributs `id`, `titre`, `description`, `statut` (TODO / DOING / DONE), `auteur`.
- **Classe `GestionnaireTaches`** : stocke les tâches et fournit les méthodes `ajouter_tache`, `supprimer_tache`, `lister_taches`, `changer_statut`.
- **Classe `ServeurTaches`** : gère le socket serveur, accepte les connexions clients et traite les requêtes JSON.

### Côté client
- **Classe `ClientTaches`** : gère la connexion au serveur, envoie et reçoit des messages.
- **Menu CLI** :
  1. Ajouter une tâche
  2. Lister les tâches
  3. Supprimer une tâche
  4. Changer le statut
  0. Quitter



## Installation

1. Cloner le dépôt :  

git clone <git@github.com:EYAhedhli/rsi2_task_manager.git>
cd projet_poo
Installer Python 3.10+ si nécessaire.

# Installer les dépendances Python :


pip install -r requirements.txt
Lancer le projet
Sans Docker
Serveur :


python serveur.py
Client :
python menu.py
Avec Docker
Dockeriser le serveur :


docker build -t serveur-image ./serveur
docker run -it -p 5000:5000 serveur-image
Dockeriser le client :


docker build -t client-image ./client
docker run -it client-image

docker-compose up