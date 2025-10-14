from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Vela, Difusor, HomeSpray

# Página principal (home.html)
def home(request):
    mostrar_tienda = request.GET.get('tienda', False)
    return render(request, "core/home.html", {"mostrar_tienda": mostrar_tienda})

# Lista de productos (productos.html)
def productos(request):
    velas = Vela.objects.all()
    difusores = Difusor.objects.all()
    homesprays = HomeSpray.objects.all()
    contexto = {"velas": velas, "difusores": difusores, "homesprays": homesprays}
    return render(request, "core/productos.html", contexto)

# Registro de usuario
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuario registrado correctamente. ¡Ahora podés iniciar sesión!")
            return redirect('login')  # Después del registro va a login, NO a productos
    else:
        form = UserCreationForm()
    return render(request, 'core/registro.html', {'form': form}) 