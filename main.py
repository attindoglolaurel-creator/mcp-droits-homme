from fastapi import FastAPI

app = FastAPI(title="MCP Droits de l'Homme")

@app.get("/")
def home():
    return {"message": "Serveur MCP droits de l'homme actif"}

@app.get("/organs")
def organs():
    return {
        "ONU": "Organes conventionnels des Nations Unies",
        "ACHPR": "Commission africaine des droits de l'homme et des peuples",
        "ACtHPR": "Cour africaine des droits de l'homme et des peuples",
        "ECOWAS": "Cour de justice de la CEDEAO"
    }
