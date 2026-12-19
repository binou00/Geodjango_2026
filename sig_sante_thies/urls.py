from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("home/", views.home),
    path("etablissement_list/", views.etablissement_list, name="etablissement_list"),
    path("detail_etablissement/<int:id>/", views.detail_etablissement, name="detail_etablissement"),
    path("creer_etablissement/", views.creer_etablissement, name="creer_etablissement"),
    path("carte/", views.carte, name="carte"),
    path("geojson/", views.geojson_data, name="geojson_data"),
]
