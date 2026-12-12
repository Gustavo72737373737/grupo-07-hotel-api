from .models import Reserva, Hospede, Quarto, Pagamento
from rest_framework import serializers

#Responsável por converter os dados das reservas
#e validar as informações recebidas pela API.
class ReservaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Reserva
        fields = [
            "id",
            "hospede",
            "quarto",
            "data_entrada",
            "data_saida",
            "valor_diaria",
            "status",
        ]
        read_only_fields = ["id"]

    # Valida se a data de saída é posterior à data de entrada.
    def validate(self, attrs):
        data_entrada = attrs.get(
            "data_entrada",
            getattr(self.instance, "data_entrada", None)
        )

        data_saida = attrs.get(
            "data_saida",
            getattr(self.instance, "data_saida", None)
        )

        if data_entrada and data_saida and data_saida <= data_entrada:
            raise serializers.ValidationError(
                {"data_saida": "A data de saída deve ser posterior à data de entrada."}
            )

        return attrs

    # Impede o cadastro de reservas com diária igual ou inferior a zero.
    def validate_valor_diaria(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O valor da diária deve ser maior que zero."
            )
        return value

class HospedeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Hospede
        fields = [
            "id",
            "nome",
            "documento",
            "telefone",
            "email",
        ]
        read_only_fields = ["id"]

class QuartoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Quarto
        fields = [
            "id",
            "numero",
            "tipo",
            "capacidade",
            "diaria_base",
        ]
        read_only_fields = ["id"]

class PagamentoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pagamento
        fields = [
            "id",
            "reserva",
            "valor",
            "forma",
            "data_pagamento",
            "status",
        ]
        read_only_fields = ["id"]