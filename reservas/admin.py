from django.contrib import admin

from .models import Hospede, Pagamento, Quarto, Reserva


class PagamentoInline(admin.TabularInline):
    model = Pagamento
    extra = 0
    fields = ("valor", "forma", "data_pagamento", "status")


@admin.register(Quarto)
class QuartoAdmin(admin.ModelAdmin):
    list_display = ("id", "numero", "tipo", "capacidade", "diaria_base")
    list_filter = ("tipo",)
    search_fields = ("numero",)


@admin.register(Hospede)
class HospedeAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "documento", "telefone", "email")
    list_filter = ("email",)
    search_fields = ("nome", "documento", "telefone", "email")


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "hospede",
        "quarto",
        "data_entrada",
        "data_saida",
        "valor_diaria",
        "status",
    )
    list_filter = ("status", "data_entrada")
    search_fields = ("hospede__nome", "hospede__documento", "quarto__numero")
    inlines = [PagamentoInline]


@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = ("id", "reserva", "valor", "forma", "data_pagamento", "status")
    list_filter = ("forma", "status", "data_pagamento")
    search_fields = (
        "reserva__id",
        "reserva__hospede__nome",
        "reserva__quarto__numero",
    )
