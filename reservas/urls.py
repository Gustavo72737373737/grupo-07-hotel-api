from .views import (ReservaViewSet, HospedeViewSet, QuartoViewSet, PagamentoViewSet, resumo_reservas,)
from rest_framework.routers import DefaultRouter
from django.urls import path

# Cria o roteador responsável por registrar as rotas do CRUD.
router = DefaultRouter()

# Registra e gera automaticamente as rotas das reservas.
router.register(r'pagamentos', PagamentoViewSet, basename='pagamento')
router.register(r'reservas', ReservaViewSet, basename='reserva')
router.register(r'hospedes', HospedeViewSet, basename='hospede')
router.register(r'quartos', QuartoViewSet, basename='quarto')

# Define as rotas adicionais da aplicação.
urlpatterns = [
    path('reservas/resumo/', resumo_reservas),
] + router.urls