from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Mon Premier Projet API",
    description="Une API simple pour apprendre pas à pas avec FastAPI",
    version="1.0"
)

# Modèle pour la création
class Tache(BaseModel):
    titre: str
    complete: bool = False

# Modèle pour la modification (tous les champs sont optionnels ou requis selon vos besoins)
class TacheModifiee(BaseModel):
    titre: str
    complete: bool

# Base de données temporaire en mémoire
base_de_donnees = [
    {"id": 1, "titre": "Apprendre les API", "complete": True},
    {"id": 2, "titre": "Créer son propre projet", "complete": False}
]

# 1. Route GET : Lire les tâches
@app.get("/taches")
def obtenir_taches():
    return {"taches": base_de_donnees}

# 2. Route POST : Ajouter une tâche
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

# 3. Route PUT : Modifier une tâche existante par son ID
@app.put("/taches/{tache_id}")
def modifier_tache(tache_id: int, tache_modifiee: TacheModifiee):
    # On cherche la tâche dans la liste
    for tache in base_de_donnees:
        if tache["id"] == tache_id:
            tache["titre"] = tache_modifiee.titre
            tache["complete"] = tache_modifiee.complete
            return {"message": "Tâche mise à jour avec succès !", "tache": tache}
    
    # Si on ne trouve pas l'ID, on renvoie une erreur 404
    raise HTTPException(status_code=404, detail="Tâche non trouvée")

# 4. Route DELETE : Supprimer une tâche par son ID
@app.delete("/taches/{tache_id}")
def supprimer_tache(tache_id: int):
    for index, tache in enumerate(base_de_donnees):
        if tache["id"] == tache_id:
            # On supprime l'élément de la liste
            tache_supprimee = base_de_donnees.pop(index)
            return {"message": "Tâche supprimée avec succès !", "tache": tache_supprimee}
    
    raise HTTPException(status_code=404, detail="Tâche non trouvée")