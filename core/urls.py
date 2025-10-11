from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Página principal (home)
    path('', views.home, name='home'),

    # Página de productos
    path('productos/', views.productos, name='productos'),

    # Registro de usuarios
    path('registro/', views.registro, name='registro'),

    # Login y Logout
    path('login/', auth_views.LoginView.as_view(
        template_name='core/login.html',
        redirect_authenticated_user=True  # evita que usuarios logueados vean el login
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
