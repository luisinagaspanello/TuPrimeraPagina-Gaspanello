from django.shortcuts import render
from core.models import Vela, Difusor, HomeSpray #absoluta

# Create your views here.

def index(request):
    return render(request, "core/index.html")

def productos(request):
    velas = Vela.objects.all()
    difusores = Difusor.objects.all()
    homesprays = HomeSpray.objects.all()
    
    contexto = {
        "velas": velas,
        "difusores": difusores,
        "homesprays": homesprays,
    }
    
    return render(request, "core/productos.html", contexto) #contexto - diccionario que tiene toda la info que uso 
