from tache import Tache

class Gestionnaire_Taches:
     def __init__(self):
         self.taches = {}
         self.next_id = 1

def ajouter_tache(self,titre,description,auteur):
    tache = Tache(self.next_id , titre, description , auteur)
    self.taches[self.next_id] = tache
    self.next_id += 1
    return tache


