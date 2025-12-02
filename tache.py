class Tache:
    #on va  crée une nouvelle tâche
    def __init__(self,id,titre,description,auteur,statut="TODO"):
        self.id = id #identifiant unique de la tache
        self.titre = titre #nom du tache
        self.description = description # Une description détaillée
        self.auteur = auteur  # Le nom de la personne qui a créé la tâche
        self.statut = statut  # Le statut de la tâche
 # Cette méthode transforme la tâche en dictionnaire
# Utile pour envoyer la tâche en JSON au client
    def to_dictionnaire(self):
        return {
            "id":self.id,
            "titre":self.titre,
            "description": self.description,
            "auteur": self.auteur,
            "statut": self.statut,
        }