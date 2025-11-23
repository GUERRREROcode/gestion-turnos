from django.contrib import admin
from .models import Aula, Reserva

@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad')
    search_fields = ('nombre',)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('aula', 'usuario', 'fecha', 'hora_inicio', 'hora_fin', 'estado')
    list_filter = ('fecha', 'aula', 'estado')
    search_fields = ('usuario__username', 'aula__nombre')
    actions = ['cancelar_reservas']

    def cancelar_reservas(self, request, queryset):
        queryset.update(estado='cancelado')
    cancelar_reservas.short_description = "Marcar reservas seleccionadas como canceladas"
