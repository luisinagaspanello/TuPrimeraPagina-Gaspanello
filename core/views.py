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

# views.py
from django.shortcuts import render
from .models import Vela, Difusor, HomeSpray

def buscar_productos(request):
    query = request.GET.get('q', '').lower()  # lo que el usuario escribe
    resultados = []

    # Filtra por clase en lugar de por nombre
    if "vela" in query:
        resultados.extend(Vela.objects.all())
    if "difusor" in query:
        resultados.extend(Difusor.objects.all())
    if "home spray" in query or "homespray" in query:
        resultados.extend(HomeSpray.objects.all())

    return render(request, 'productos.html', {'resultados': resultados})

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegistroUsuarioForm

def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("productos")  # o a la página principal
    else:
        form = RegistroUsuarioForm()
    return render(request, "registro.html", {"form": form})

from django.contrib.auth import login
from .forms import RegistroUsuarioForm
from django.shortcuts import render, redirect

def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("productos")  # redirige a la lista de productos
    else:
        form = RegistroUsuarioForm()
    return render(request, "registro.html", {"form": form})

#registrarse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuario registrado correctamente. ¡Ahora podés iniciar sesión!")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'core/registro.html', {'form': form})
