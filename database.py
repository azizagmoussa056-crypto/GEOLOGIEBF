import sqlite3
import os
os.makedirs("data", exist_ok=True)
from datetime import datetime
from pyproj import Transformer

# Convertisseur GPS (WGS84) -> UTM Zone 30N (Burkina Faso)
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32630", always_xy=True)

def init_db():
    conn = sqlite3.connect("data/campagne_terrain.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code_station TEXT NOT NULL,
            date_heure TEXT,
            latitude REAL,
            longitude REAL,
            utm_x REAL,
            utm_y REAL,
            lithologie TEXT,
            alteration TEXT,
            direction_deg INTEGER,
            pendage_deg INTEGER,
            sens_pendage TEXT,
            observations TEXT
        )
    """)
    conn.commit()
    conn.close()

def ajouter_station(code, lat, lon, litho, alt, direction, pendage, sens, obs):
    utm_x, utm_y = transformer.transform(lon, lat)
    conn = sqlite3.connect("data/campagne_terrain.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO stations (
            code_station, date_heure, latitude, longitude, utm_x, utm_y,
            lithologie, alteration, direction_deg, pendage_deg, sens_pendage, observations
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        code, datetime.now().strftime("%Y-%m-%d %H:%M"),
        lat, lon, round(utm_x, 2), round(utm_y, 2),
        litho, alt, direction, pendage, sens, obs
    ))
    conn.commit()
    conn.close()

def lire_stations():
    conn = sqlite3.connect("data/campagne_terrain.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM stations ORDER BY id DESC")
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows
