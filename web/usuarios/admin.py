from django.contrib import admin

from .models import Taller


@admin.register(Taller)
class TallerAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'usuario', 'telefono', 'cuota_al_dia')
    search_fields = ('nombre',)
