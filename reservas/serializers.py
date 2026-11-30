from rest_framework import serializers
from .models import Reserva

class ReservaSerializer(serializers.ModelSerializer):
    #Responsável por converter os dados das reservas
    #e validar as informações recebidas pela API.

    class Meta:
        model = Reserva
        fields = [
            "id",
            "hospede_nome",
            "numero_quarto",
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
