from django.contrib import admin
from core.models import Vela, Difusor, HomeSpray

@admin.register(Vela)
class VelaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "aroma", "precio")
    search_fields = ("nombre", "aroma")
    list_filter = ("precio",)
    ordering = ("nombre", "aroma", "precio")

@admin.register(Difusor)
class DifusorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "duracion_horas", "precio")
    search_fields = ("nombre",)
    list_filter = ("precio",)
    ordering = ("nombre", "duracion_horas", "precio")

@admin.register(HomeSpray)
class HomeSprayAdmin(admin.ModelAdmin):
    list_display = ("nombre", "volumen_ml", "precio")
    search_fields = ("nombre",)
    list_filter = ("precio",)
    ordering = ("nombre", "volumen_ml", "precio")
