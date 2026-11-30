from django.contrib import admin

from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("id", "hospede_nome", "numero_quarto", "data_entrada", "data_saida", "valor_diaria", "status")
    list_filter = ("status", "data_entrada")
    search_fields = ("hospede_nome",)
