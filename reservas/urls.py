from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ReservaViewSet, resumo_reservas

# Cria o roteador responsável por registrar as rotas do CRUD.
router = DefaultRouter()

# Registra e gera automaticamente as rotas das reservas.
router.register(r'reservas', ReservaViewSet, basename='reserva')

# Define as rotas adicionais da aplicação.
urlpatterns = [
    path('reservas/resumo/', resumo_reservas),
] + router.urls