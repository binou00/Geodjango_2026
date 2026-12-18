from pathlib import Path
from tabnanny import verbose

from django.contrib.gis.utils import LayerMapping

from sig_sante_thies.models import Commune

commune_mapping = {"nom": "NOM_COMM", "poly": "POLYGON"}

commune_shp = (
    Path(__file__).parent / "data" / "Com_dept_Thies" / "Limites_communes_thies.shp"
)


def run():
    print("Chargements communes...")
    lm_commune = LayerMapping(Commune, commune_shp, commune_mapping, transform=True)
    lm_commune.save(strict=False, verbose=verbose)
    print("chargement communes effecif \n***********")
