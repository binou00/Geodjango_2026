from django.contrib import admin

from .models import Categorie, Commune, Etablissement

admin.site.register(Categorie)
admin.site.register(Etablissement)
admin.site.register(Commune)
