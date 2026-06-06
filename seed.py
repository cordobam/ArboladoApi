"""
Poblar la base de datos con especies nativas de Argentina.
Ejecutar una sola vez: python seed.py
"""

from app.core.database import SessionLocal
from app.models.species import Species

SPECIES = [
    {"common_name": "Lapacho rosado",   "scientific_name": "Handroanthus impetiginosus", "family": "Bignoniaceae",
     "care_notes": "Riego moderado. Tolera sequías. Florece en invierno-primavera."},
    {"common_name": "Jacarandá",        "scientific_name": "Jacaranda mimosifolia",      "family": "Bignoniaceae",
     "care_notes": "Prefiere suelos bien drenados. Riego regular. Florece en primavera."},
    {"common_name": "Tipa blanca",      "scientific_name": "Tipuana tipu",               "family": "Fabaceae",
     "care_notes": "Crecimiento rápido. Riego abundante los primeros años. Buena sombra."},
    {"common_name": "Palo borracho",    "scientific_name": "Ceiba speciosa",             "family": "Malvaceae",
     "care_notes": "Muy resistente a la sequía. Espinas en el tronco. Florece en otoño."},
    {"common_name": "Árbol de seda",    "scientific_name": "Albizia julibrissin",        "family": "Fabaceae",
     "care_notes": "Crecimiento rápido. Requiere poda formativa."},
    {"common_name": "Ceibo",            "scientific_name": "Erythrina crista-galli",     "family": "Fabaceae",
     "care_notes": "Flor nacional argentina. Prefiere suelos húmedos. Resiste inundaciones."},
    {"common_name": "Algarrobo blanco", "scientific_name": "Prosopis alba",              "family": "Fabaceae",
     "care_notes": "Extremadamente resistente a la sequía. Madera muy dura."},
    {"common_name": "Quebracho blanco", "scientific_name": "Aspidosperma quebracho-blanco","family": "Apocynaceae",
     "care_notes": "Crecimiento lento. Muy longevo. No requiere riego una vez establecido."},
]


def seed():
    db = SessionLocal()
    try:
        for sp_data in SPECIES:
            exists = db.query(Species).filter(
                Species.scientific_name == sp_data["scientific_name"]
            ).first()
            if not exists:
                db.add(Species(**sp_data))
        db.commit()
        print(f"Seed completado: {len(SPECIES)} especies cargadas.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
