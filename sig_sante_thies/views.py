from django.shortcuts import get_object_or_404, redirect, render

from .forms import EtablissementModelForm
from .models import Etablissement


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




        


