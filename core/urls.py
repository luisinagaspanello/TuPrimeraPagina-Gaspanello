from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.conf import settings
from django.conf.urls.static import static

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

# 👇 Esta parte se agrega, no se reemplaza
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
