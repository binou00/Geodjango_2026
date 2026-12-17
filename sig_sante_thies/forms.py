from django import forms

from .models import Categorie, Etablissement


class EtablissementModelForm(forms.ModelForm):
    class Meta:
        model = Etablissement
        fields = ["nom", "categorie"]
        labels = {
            "nom": "Nom de l'établissement",
            "categorie": "Catégorie",
        }
        widgets = {
            "nom": forms.TextInput(attrs={"class": "form-control", "placeholder": "Nom de l'établissement"}),
            "categorie": forms.Select(attrs={"class": "form-select"}),
        }



