import json

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import EtablissementModelForm
from .models import Commune, Etablissement


def etablissement_list(request):
    etablissements = Etablissement.objects.select_related("categorie").all()
    return render(request, "etablissement_list.html", {"etablissements": etablissements})


def detail_etablissement(request, id):
    etablissement = get_object_or_404(Etablissement, id=id)
    return render(request, "detail_etablissement.html", {"etablissement": etablissement})


def home(request):
    return render(request, "home.html")


def creer_etablissement(request):
    if request.method == "POST":
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("etablissement_list")
    else:
        form = EtablissementModelForm()
    return render(request, "creer_etablissement.html", {"form": form})


def carte(request):
    return render(request, "carte.html")


def geojson_data(request):
    geojson = {
        "type": "FeatureCollection",
        "features": [],
    }

    # 1. Récupération des communes (polygones)
    communes = Commune.objects.exclude(poly__isnull=True)

    for commune in communes:
        geojson["features"].append({
            "type": "Feature",
            "properties": {
                "nom": commune.nom,
                "type": "commune",
            },
            "geometry": json.loads(commune.poly.geojson),
        })

    # 2. Récupération des établissements (points)
    etablissements = (
        Etablissement.objects.select_related("categorie", "commune")
        .exclude(geom__isnull=True)
    )

    for eta in etablissements:
        geojson["features"].append({
            "type": "Feature",
            "properties": {
                "nom": eta.nom,
                "categorie_nom": eta.categorie.nom,
                "commune_nom": eta.commune.nom if eta.commune else "",
                "url": reverse("detail_etablissement", args=[eta.id]),
                "type": "etablissement",
            },
            "geometry": {
                "type": "Point",
                "coordinates": [eta.geom.x, eta.geom.y],
            },
        })

    return JsonResponse(geojson, json_dumps_params={"ensure_ascii": False})
