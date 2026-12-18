from pathlib import Path

from django.contrib.gis.utils import LayerMapping

from sig_sante_thies.models import Categorie, Etablissement


layer_mapping = {
    "nom": "DESIGNATIO",
    "categorie": {"nom": "DESCRIPTIF"},
    "geom": "POINT",
    "commune": {"nom": "CCRCA"},
}

sante_shp = Path(__file__).parent / "data" / "Sante_thies" / "sante_thies.shp"


def run():
    # Creer les categories d'établissements si elle n'existent pas déjà
    Categories = [
        "Hôpital privé",
        "Hôpital public",
        "Centre de santé",
        "Centre medico social",
        "Poste de santé",
    ]
    for category in Categories:
        Categorie.objects.get_or_create(nom=category)
    # Charger les données des établissements avec leurs catégories et les coordonnées géographiques
    print("Chargement des établissements de santé...")
    LayerMapping(Etablissement, sante_shp, layer_mapping, transform=True).save(
        strict=False,
    )
