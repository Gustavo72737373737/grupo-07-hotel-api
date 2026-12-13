from .serializers import (ReservaSerializer, HospedeSerializer, QuartoSerializer, PagamentoSerializer,)
from .models import Reserva, Hospede, Quarto, Pagamento
from rest_framework.decorators import api_view, action
from rest_framework.exceptions import ValidationError
from django.db.models.deletion import ProtectedError
from django.utils.dateparse import parse_date
from rest_framework.response import Response
from django.db.models import Count, Q
from rest_framework import viewsets
from rest_framework import status

# Reutiliza o tratamento de exclusões protegidas.
class ProtectedDeleteMixin:

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        try:
            self.perform_destroy(instance)
        except ProtectedError:
            return Response(
                {
                    "erro": "Não é possível excluir este registro porque existem registros vinculados."
                },
                status=status.HTTP_409_CONFLICT
            )

        return Response(status=status.HTTP_204_NO_CONTENT)

# Responsável pelas operações CRUD das reservas.
class ReservaViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer

    # Aplica filtros na listagem de reservas.
    def get_queryset(self):
        queryset = Reserva.objects.all()

        status_filtro = self.request.query_params.get('status')
        data_entrada = self.request.query_params.get('data_entrada')
        hospede_id = self.request.query_params.get('hospede')
        quarto_id = self.request.query_params.get('quarto')
        

        if status_filtro:
            queryset = queryset.filter(status=status_filtro)

        if data_entrada:
            data_validada = parse_date(data_entrada)

            if data_validada is None:
                raise ValidationError({
                    'data_entrada': 'Informe uma data válida no formato YYYY-MM-DD.'
                })

            queryset = queryset.filter(data_entrada=data_validada)

        
        if hospede_id:
            queryset = queryset.filter(hospede_id=hospede_id)

        if quarto_id:
            queryset = queryset.filter(quarto_id=quarto_id)


        return queryset

    # Ação personalizada para realizar o check-in de uma reserva.
    @action(detail=True, methods=['post'])
    def check_in(self, request, pk=None):
        reserva = self.get_object()

        if reserva.status != Reserva.Status.RESERVADA:
            return Response (
                {'erro': 'Não é possível realizar o check-in desta reserva.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        reserva.status = Reserva.Status.HOSPEDADO
        reserva.save()

        return Response(
            {'mensagem': 'Check-in realizado com sucesso!'},
            status=status.HTTP_200_OK
        )

# Responsável pelas operações CRUD dos hóspedes.
class HospedeViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Hospede.objects.all()
    serializer_class = HospedeSerializer

# Responsável pelas operações CRUD dos quartos.
class QuartoViewSet(ProtectedDeleteMixin, viewsets.ModelViewSet):
    queryset = Quarto.objects.all()
    serializer_class = QuartoSerializer

# Responsável pelas operações CRUD dos pagamentos.
class PagamentoViewSet(viewsets.ModelViewSet):
    serializer_class = PagamentoSerializer

    def get_queryset(self):
        queryset = Pagamento.objects.all()

        reserva_id = self.request.query_params.get('reserva')

        if reserva_id:
            if not reserva_id.isdigit() or int(reserva_id) <= 0:
                raise ValidationError({
                    'erro': 'Informe um ID de reserva válido.'
                })

            queryset = queryset.filter(reserva_id=reserva_id)

        return queryset


# Responsável por apresentar o resumo das reservas.
@api_view(['GET'])
def resumo_reservas(request):
    resumo = Reserva.objects.aggregate(
        total=Count('id'),
        reservadas=Count('id', filter=Q(status='reservada')),
        hospedados=Count('id', filter=Q(status='hospedado')),
        finalizadas=Count('id', filter=Q(status='finalizada')),
        canceladas=Count('id', filter=Q(status='cancelada')),
    )

    return Response(resumo)


    

