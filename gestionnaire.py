from tache import Tache

class GestionnaireTaches:
    def __init__(self):
        self.taches = {}  # Dictionnaire qui stocke les tâches
        self.next_id = 1  # ID auto-incrémenté

    def ajouter_tache(self, titre, description, auteur):
        # Créer une nouvelle tâche avec un ID automatique
        tache = Tache(self.next_id, titre, description, auteur)
        # Stocker la tâche dans le dictionnaire
        self.taches[self.next_id] = tache
        # Incrémenter l'ID pour la prochaine tâche
        self.next_id += 1
        return tache

    def supprimer_tache(self, id):
        # Retirer une tâche selon son ID (retourne None si l’ID n’existe pas)
        return self.taches.pop(id, None)

    def lister_taches(self):
        # Retourner une liste de toutes les tâches existantes
        return list(self.taches.values()

    def changer_statut(self, id, statut):
        # Vérifier si une tâche existe avec cet ID
        if id in self.taches:
            # Modifier son statut
            self.taches[id].statut = statut
            return True
        # ID inexistant
        return False
