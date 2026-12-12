from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Quarto(models.Model):
    class Tipo(models.TextChoices):
        SOLTEIRO = "solteiro", "Solteiro"
        CASAL = "casal", "Casal"
        SUITE = "suite", "Suite"

    numero = models.CharField(max_length=10, unique=True)
    tipo = models.CharField(max_length=10, choices=Tipo.choices)
    capacidade = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    diaria_base = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )

    class Meta:
        ordering = ["numero"]

    def __str__(self):
        return f"Quarto {self.numero} ({self.get_tipo_display()})"


class Hospede(models.Model):
    nome = models.CharField(max_length=120)
    documento = models.CharField(max_length=20, unique=True)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()

    class Meta:
        ordering = ["nome", "id"]

    def __str__(self):
        return f"{self.nome} ({self.documento})"


class Reserva(models.Model):
    class Status(models.TextChoices):
        RESERVADA = "reservada", "Reservada"
        HOSPEDADO = "hospedado", "Hospedado"
        FINALIZADA = "finalizada", "Finalizada"
        CANCELADA = "cancelada", "Cancelada"

    hospede = models.ForeignKey(
        Hospede,
        on_delete=models.PROTECT,
        related_name="reservas",
    )
    quarto = models.ForeignKey(
        Quarto,
        on_delete=models.PROTECT,
        related_name="reservas",
    )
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
        return f"{self.hospede.nome} - quarto {self.quarto.numero} ({self.data_entrada})"


class Pagamento(models.Model):
    class Forma(models.TextChoices):
        DINHEIRO = "dinheiro", "Dinheiro"
        CARTAO = "cartao", "Cartao"
        PIX = "pix", "Pix"

    class Status(models.TextChoices):
        PENDENTE = "pendente", "Pendente"
        PAGO = "pago", "Pago"
        ESTORNADO = "estornado", "Estornado"

    reserva = models.ForeignKey(
        Reserva,
        on_delete=models.PROTECT,
        related_name="pagamentos",
    )
    valor = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    forma = models.CharField(max_length=10, choices=Forma.choices)
    data_pagamento = models.DateTimeField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDENTE,
    )

    class Meta:
        ordering = ["-data_pagamento", "-id"]

    def __str__(self):
        return f"Reserva #{self.reserva_id} - R$ {self.valor} ({self.get_status_display()})"
