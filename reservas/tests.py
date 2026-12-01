from django.urls import reverse
from rest_framework.test import APITestCase
from .models import Reserva


class ReservaAPITest(APITestCase):
    def setUp(self):
        self.url = reverse('reserva-list')
        self.dados = {
            'hospede_nome': 'Joao Silva', 'numero_quarto': 105,
            'data_entrada': '2026-12-10', 'data_saida': '2026-12-15',
            'valor_diaria': '150.00', 'status': 'reservada',
        }
        self.reserva = Reserva.objects.create(**self.dados)
        self.detalhe = reverse('reserva-detail', args=[self.reserva.pk])
        self.checkin = reverse('reserva-check-in', args=[self.reserva.pk])

    def test_01_listar(self):
        r = self.client.get(self.url)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 1)
        self.assertEqual(r.data[0]['id'], self.reserva.pk)

    def test_02_criar(self):
        r = self.client.post(self.url, self.dados, format='json')
        self.assertEqual(r.status_code, 201)
        self.assertTrue(Reserva.objects.filter(pk=r.data['id']).exists())
        self.assertEqual(Reserva.objects.count(), 2)

    def test_03_detalhar(self):
        r = self.client.get(self.detalhe)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data['hospede_nome'], 'Joao Silva')

    def test_04_put(self):
        dados = {**self.dados, 'hospede_nome': 'Maria Silva', 'numero_quarto': 203}
        r = self.client.put(self.detalhe, dados, format='json')
        self.assertEqual(r.status_code, 200)
        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.hospede_nome, 'Maria Silva')
        self.assertEqual(self.reserva.numero_quarto, 203)

    def test_05_patch(self):
        r = self.client.patch(self.detalhe, {'numero_quarto': 202}, format='json')
        self.assertEqual(r.status_code, 200)
        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.numero_quarto, 202)
        self.assertEqual(self.reserva.hospede_nome, 'Joao Silva')

    def test_06_excluir(self):
        r = self.client.delete(self.detalhe)
        self.assertEqual(r.status_code, 204)
        self.assertEqual(r.content, b'')
        self.assertFalse(Reserva.objects.filter(pk=self.reserva.pk).exists())

    def test_07_consultar_apos_exclusao(self):
        self.client.delete(self.detalhe)
        self.assertEqual(self.client.get(self.detalhe).status_code, 404)

    def verificar_post_invalido(self, campo, valor):
        r = self.client.post(self.url, {**self.dados, campo: valor}, format='json')
        self.assertEqual(r.status_code, 400)
        self.assertIn(campo, r.data)
        self.assertEqual(Reserva.objects.count(), 1)

    def test_08_saida_anterior(self):
        self.verificar_post_invalido('data_saida', '2026-12-09')

    def test_09_datas_iguais(self):
        self.verificar_post_invalido('data_saida', '2026-12-10')

    def test_10_diaria_negativa(self):
        self.verificar_post_invalido('valor_diaria', '-1.00')

    def test_11_diaria_zero(self):
        self.verificar_post_invalido('valor_diaria', '0.00')

    def test_12_status_invalido(self):
        self.verificar_post_invalido('status', 'inexistente')

    def test_13_campo_obrigatorio(self):
        dados = self.dados.copy()
        del dados['hospede_nome']
        r = self.client.post(self.url, dados, format='json')
        self.assertEqual(r.status_code, 400)
        self.assertIn('hospede_nome', r.data)

    def test_14_data_invalida(self):
        self.verificar_post_invalido('data_entrada', 'abc')

    def test_15_patch_datas_incompativeis(self):
        r = self.client.patch(self.detalhe, {'data_entrada': '2026-12-16'}, format='json')
        self.assertEqual(r.status_code, 400)
        self.reserva.refresh_from_db()
        self.assertEqual(str(self.reserva.data_entrada), '2026-12-10')

    def test_16_put_diaria_invalida(self):
        r = self.client.put(self.detalhe, {**self.dados, 'valor_diaria': '0.00'}, format='json')
        self.assertEqual(r.status_code, 400)
        self.reserva.refresh_from_db()
        self.assertEqual(str(self.reserva.valor_diaria), '150.00')

    def preparar_filtros(self):
        Reserva.objects.create(**{**self.dados, 'status': 'hospedado'})
        Reserva.objects.create(**{**self.dados, 'data_entrada': '2026-12-11'})

    def test_17_filtro_reservada(self):
        self.preparar_filtros()
        r = self.client.get(self.url, {'status': 'reservada'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 2)
        self.assertTrue(all(x['status'] == 'reservada' for x in r.data))

    def test_18_filtro_hospedado(self):
        self.preparar_filtros()
        r = self.client.get(self.url, {'status': 'hospedado'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 1)
        self.assertEqual(r.data[0]['status'], 'hospedado')

    def test_19_filtro_data(self):
        self.preparar_filtros()
        r = self.client.get(self.url, {'data_entrada': '2026-12-10'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.data), 2)
        self.assertTrue(all(x['data_entrada'] == '2026-12-10' for x in r.data))

    def test_20_filtros_combinados(self):
        self.preparar_filtros()
        r = self.client.get(self.url, {'status': 'reservada', 'data_entrada': '2026-12-10'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual([x['id'] for x in r.data], [self.reserva.pk])

    def test_21_filtro_sem_resultados(self):
        r = self.client.get(self.url, {'status': 'cancelada'})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, [])

    def test_22_resumo(self):
        self.preparar_filtros()
        for situacao in ['finalizada', 'cancelada']:
            Reserva.objects.create(**{**self.dados, 'status': situacao})
        r = self.client.get('/api/reservas/resumo/')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, {'total': 5, 'reservadas': 2, 'hospedados': 1,
                                  'finalizadas': 1, 'canceladas': 1})

    def test_23_checkin_valido(self):
        r = self.client.post(self.checkin)
        self.assertEqual(r.status_code, 200)
        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.status, 'hospedado')

    def verificar_checkin_bloqueado(self, situacao):
        self.reserva.status = situacao
        self.reserva.save()
        r = self.client.post(self.checkin)
        self.assertEqual(r.status_code, 400)
        self.assertIn('erro', r.data)
        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.status, situacao)

    def test_24_checkin_repetido(self):
        self.assertEqual(self.client.post(self.checkin).status_code, 200)
        self.verificar_checkin_bloqueado('hospedado')

    def test_25_checkin_cancelada(self):
        self.verificar_checkin_bloqueado('cancelada')

    def test_26_checkin_finalizada(self):
        self.verificar_checkin_bloqueado('finalizada')

    def test_27_checkin_id_inexistente(self):
        self.assertEqual(self.client.post(reverse('reserva-check-in', args=[999999])).status_code, 404)

    def test_28_id_inexistente(self):
        self.assertEqual(self.client.get(reverse('reserva-detail', args=[999999])).status_code, 404)

    def test_29_delete_listagem(self):
        self.assertEqual(self.client.delete(self.url).status_code, 405)

    def test_30_get_checkin(self):
        self.assertEqual(self.client.get(self.checkin).status_code, 405)
