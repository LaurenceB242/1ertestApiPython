from fastapi import FastAPI
from pydantic import BaseModel

# 1. On initialise l'API
app = FastAPI(
    title="Mon Premier Projet API",
    description="Une API simple pour apprendre pas à pas",
    version="1.0"
)

# 2. On définit un modèle de données (ce que l'utilisateur doit envoyer)
class Tache(BaseModel):
    titre: str
    complete: bool = False

# Notre "base de données" temporaire en mémoire
base_de_donnees = [
    {"id": 1, "titre": "Apprendre les API", "complete": True},
    {"id": 2, "titre": "Créer son propre projet", "complete": False}
]

# 3. Route GET : Lire les tâches
@app.get("/taches")
def obtenir_taches():
    return {"taches": base_de_donnees}

# 4. Route POST : Ajouter une tâche
@app.post("/taches")
def ajouter_tache(tache: Tache):
    nouvel_id = len(base_de_donnees) + 1
    nouvelle_tache = {
        "id": nouvel_id,
        "titre": tache.titre,
        "complete": tache.complete
    }
    base_de_donnees.append(nouvelle_tache)
    return {"message": "Tâche ajoutée avec succès !", "tache": nouvelle_tache}