from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # 🔹 Página principal
    path('', views.index, name='index'),

    # 🔹 Lista o buscador de productos
    path('productos/', views.productos, name='productos'),

    # 🔹 Registro
    path('registro/', views.registro, name='registro'),

    # 🔹 Login (template dentro de core/templates/core/login.html)
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),

    # 🔹 Logout
    path('logout/', auth_views.LogoutView.as_view(next_page='productos'), name='logout'),
]


