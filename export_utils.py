import pandas as pd
import database

def exporter_vers_excel():
    stations = database.lire_stations()
    df = pd.DataFrame(stations)
    chemin_fichier = "data/releves_geologie_bf.xlsx"
    df.to_excel(chemin_fichier, index=False)
    return chemin_fichier