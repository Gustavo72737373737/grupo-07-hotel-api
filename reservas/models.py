from django.db import models


class Reserva(models.Model):
    class Status(models.TextChoices):
        RESERVADA = "reservada", "Reservada"
        HOSPEDADO = "hospedado", "Hospedado"
        FINALIZADA = "finalizada", "Finalizada"
        CANCELADA = "cancelada", "Cancelada"

    hospede_nome = models.CharField(max_length=150)
    numero_quarto = models.PositiveIntegerField()
    data_entrada = models.DateField()
    data_saida = models.DateField()
    valor_diaria = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.RESERVADA,
    )

    class Meta:
        ordering = ["-data_entrada", "-id"]

    def __str__(self):
        return f"{self.hospede_nome} - quarto {self.numero_quarto} ({self.data_entrada})"
