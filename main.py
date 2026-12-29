from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import Request, BackgroundTasks
from alerte_email import envoyer_alerte_utilisateur
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import database
import export_utils
app = FastAPI(title="GéologieBF API")
# Crée la base de données automatiquement au démarrage
database.init_db()

class StationInput(BaseModel):
    code_station: str
    latitude: float
    longitude: float
    lithologie: str
    alteration: str = ""
    direction_deg: int = 0
    pendage_deg: int = 0
    sens_pendage: str = ""
    observations: str = ""

@app.post("/api/stations")
def creer_station(station: StationInput):
    database.ajouter_station(
        station.code_station, station.latitude, station.longitude,
        station.lithologie, station.alteration, station.direction_deg,
        station.pendage_deg, station.sens_pendage, station.observations
    )
    return {"message": "Station enregistrée avec succès"}

@app.get("/api/stations")
def obtenir_stations():
    return database.lire_stations()

@app.get("/api/export/excel")
def telecharger_excel():
    chemin = export_utils.expoapprter_vers_excel()
    return FileResponse(
        path=chemin,
        filename="releves_geologie_bf.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# Affiche ton interface HTML
class InfosConnexion(BaseModel):
    nom: str
    prenom: str
    profil: str

@app.post("/api/connexion")
def enregistrer_connexion(infos: InfosConnexion, request: Request, background_tasks: BackgroundTasks):
    ip = request.client.host if request.client else "Inconnue"
    background_tasks.add_task(
        envoyer_alerte_utilisateur,
        infos.nom.strip(),
        infos.prenom.strip(),
        infos.profil.strip(),
        ip,
    )
    return {"statut": "ok"}
app.mount("/", StaticFiles(directory="static", html=True), name="static")