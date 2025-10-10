from django.contrib import admin
from core.models import Vela
# Register your models here.


# Register your models here.

# admin.site.register(Estudiante)


@admin.register(Vela)
class VelaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "aroma", "precio",)
    search_fields = ("nombre",)
    list_filter = ("precio", "nombre",)
    ordering = ("nombre", "aroma", "precio", )
   

