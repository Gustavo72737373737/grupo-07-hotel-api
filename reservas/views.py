from rest_framework.decorators import api_view
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from .models import Reserva
from .serializers import ReservaSerializer

# Responsável pelas operações CRUD das reservas.
class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer

    # Aplica filtros na listagem de reservas.
    def get_queryset(self):
        queryset = Reserva.objects.all()

        status = self.request.query_params.get('status')
        data_entrada = self.request.query_params.get('data_entrada')

        if status:
            queryset = queryset.filter(status=status)

        if data_entrada:
            queryset = queryset.filter(data_entrada=data_entrada)

        return queryset

    # Ação personalizada para realizar o check-in de uma reserva.
    @action(detail=True, methods=['post'])
    def check_in (self, request, pk=None):
        reserva = self.get_object()

        if reserva.status != 'reservada':
            return Response (
                {'erro': 'Não é possível realizar o check-in desta reserva.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        reserva.status = 'hospedado'
        reserva.save()

        return Response(
            {'mensagem': 'Check-in realizado com sucesso!'},
            status=status.HTTP_200_OK
        )

# Responsável por apresentar o resumo das reservas.
@api_view(['GET'])
def resumo_reservas(request):
    resumo = {
        'total': Reserva.objects.count(),
        'reservadas': Reserva.objects.filter(status='reservada').count(),
        'hospedados': Reserva.objects.filter(status='hospedado').count(),
        'finalizadas': Reserva.objects.filter(status='finalizada').count(),
        'canceladas': Reserva.objects.filter(status='cancelada').count(),
    }

    return Response(resumo)