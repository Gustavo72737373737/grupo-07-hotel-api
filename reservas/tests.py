
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import Reserva, Hospede, Quarto, Pagamento


class ReservaAPITest(APITestCase):

    def setUp(self):
        self.url = reverse('reserva-list')

        # Cadastro de hospedes
        self.hospede = Hospede.objects.create(
            nome='Joao Silva',
            documento='11111111111',
            telefone='98999999999',
            email='joao@email.com'
        )

        self.outro_hospede = Hospede.objects.create(
            nome='Maria Silva',
            documento='22222222222',
            telefone='98888888888',
            email='maria@email.com'
        )

        # Cadastro de quartos
        self.quarto = Quarto.objects.create(
            numero='105',
            tipo='solteiro',
            capacidade=1,
            diaria_base='150.00'
        )

        self.outro_quarto = Quarto.objects.create(
            numero='203',
            tipo='casal',
            capacidade=2,
            diaria_base='200.00'
        )

        # Dados enviados pela API
        self.dados = {
            'hospede': self.hospede.pk,
            'quarto': self.quarto.pk,
            'data_entrada': '2026-12-10',
            'data_saida': '2026-12-15',
            'valor_diaria': '150.00',
            'status': 'reservada',
        }

        # Criacao da reserva inicial
        self.reserva = Reserva.objects.create(
            hospede=self.hospede,
            quarto=self.quarto,
            data_entrada='2026-12-10',
            data_saida='2026-12-15',
            valor_diaria='150.00',
            status='reservada'
        )

        self.detalhe = reverse(
            'reserva-detail', args=[self.reserva.pk]
        )

        self.checkin = reverse(
            'reserva-check-in', args=[self.reserva.pk]
        )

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
        self.assertEqual(r.data['hospede'], self.hospede.pk)
        self.assertEqual(r.data['quarto'], self.quarto.pk)

    def test_04_put(self):
        dados = {
            **self.dados,
            'hospede': self.outro_hospede.pk,
            'quarto': self.outro_quarto.pk
        }

        r = self.client.put(self.detalhe, dados, format='json')
        self.assertEqual(r.status_code, 200)

        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.hospede_id, self.outro_hospede.pk)
        self.assertEqual(self.reserva.quarto_id, self.outro_quarto.pk)

    def test_05_patch(self):
        r = self.client.patch(
            self.detalhe,
            {'quarto': self.outro_quarto.pk},
            format='json'
        )

        self.assertEqual(r.status_code, 200)

        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.quarto_id, self.outro_quarto.pk)
        self.assertEqual(self.reserva.hospede_id, self.hospede.pk)

    def test_06_excluir(self):
        r = self.client.delete(self.detalhe)
        self.assertEqual(r.status_code, 204)
        self.assertFalse(Reserva.objects.filter(pk=self.reserva.pk).exists())

    def test_07_consultar_apos_exclusao(self):
        self.client.delete(self.detalhe)
        self.assertEqual(self.client.get(self.detalhe).status_code, 404)

    def verificar_post_invalido(self, campo, valor):
        r = self.client.post(
            self.url,
            {**self.dados, campo: valor},
            format='json'
        )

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
        del dados['hospede']

        r = self.client.post(self.url, dados, format='json')

        self.assertEqual(r.status_code, 400)
        self.assertIn('hospede', r.data)

    def test_14_data_invalida(self):
        self.verificar_post_invalido('data_entrada', 'abc')

    def test_15_patch_datas_incompativeis(self):
        r = self.client.patch(
            self.detalhe,
            {'data_entrada': '2026-12-16'},
            format='json'
        )

        self.assertEqual(r.status_code, 400)
        self.reserva.refresh_from_db()
        self.assertEqual(str(self.reserva.data_entrada), '2026-12-10')

    def test_16_put_diaria_invalida(self):
        r = self.client.put(
            self.detalhe,
            {**self.dados, 'valor_diaria': '0.00'},
            format='json'
        )

        self.assertEqual(r.status_code, 400)
        self.reserva.refresh_from_db()
        self.assertEqual(str(self.reserva.valor_diaria), '150.00')

    def preparar_filtros(self):
        Reserva.objects.create(
            hospede=self.hospede,
            quarto=self.quarto,
            data_entrada='2026-12-10',
            data_saida='2026-12-15',
            valor_diaria='150.00',
            status='hospedado'
        )

        Reserva.objects.create(
            hospede=self.hospede,
            quarto=self.quarto,
            data_entrada='2026-12-11',
            data_saida='2026-12-16',
            valor_diaria='150.00',
            status='reservada'
        )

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

    def test_20_filtros_combinados(self):
        self.preparar_filtros()

        r = self.client.get(
            self.url,
            {'status': 'reservada', 'data_entrada': '2026-12-10'}
        )

        self.assertEqual(r.status_code, 200)
        self.assertEqual([x['id'] for x in r.data], [self.reserva.pk])

    def test_21_filtro_sem_resultados(self):
        r = self.client.get(self.url, {'status': 'cancelada'})

        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, [])

    def test_22_resumo(self):
        self.preparar_filtros()

        for situacao in ['finalizada', 'cancelada']:
            Reserva.objects.create(
                hospede=self.hospede,
                quarto=self.quarto,
                data_entrada='2026-12-10',
                data_saida='2026-12-15',
                valor_diaria='150.00',
                status=situacao
            )

        r = self.client.get('/api/reservas/resumo/')

        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, {
            'total': 5,
            'reservadas': 2,
            'hospedados': 1,
            'finalizadas': 1,
            'canceladas': 1
        })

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
        url = reverse('reserva-check-in', args=[999999])
        self.assertEqual(self.client.post(url).status_code, 404)

    def test_28_id_inexistente(self):
        url = reverse('reserva-detail', args=[999999])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_29_delete_listagem(self):
        self.assertEqual(self.client.delete(self.url).status_code, 405)

    def test_30_get_checkin(self):
        self.assertEqual(self.client.get(self.checkin).status_code, 405)


class RecursosAPITest(APITestCase):

    def setUp(self):
        # Cadastro de hospede
        self.hospede = Hospede.objects.create(
            nome='Carlos Souza',
            documento='33333333333',
            telefone='98999999999',
            email='carlos@email.com'
        )

        # Cadastro de quarto
        self.quarto = Quarto.objects.create(
            numero='301',
            tipo='suite',
            capacidade=2,
            diaria_base='250.00'
        )

        # Reserva para testes de pagamento
        self.reserva = Reserva.objects.create(
            hospede=self.hospede,
            quarto=self.quarto,
            data_entrada='2026-12-12',
            data_saida='2026-12-15',
            valor_diaria='250.00',
            status='reservada'
        )

            # TESTES DA API DE HOSPEDES

    def test_31_listar_hospedes(self):
        url = reverse('hospede-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)

    def test_32_criar_hospede(self):
        dados = {
            'nome': 'Ana Costa',
            'documento': '44444444444',
            'telefone': '98977777777',
            'email': 'ana@email.com'
        }

        response = self.client.post(
            reverse('hospede-list'),
            dados,
            format='json'
        )

        self.assertEqual(response.status_code, 201)

    def test_33_atualizar_hospede(self):
        url = reverse('hospede-detail', args=[self.hospede.pk])

        dados = {'telefone': '98966666666'}

        response = self.client.patch(
            url,
            dados,
            format='json'
        )

        self.assertEqual(response.status_code, 200)

    def test_34_excluir_hospede_vinculado(self):
        url = reverse('hospede-detail', args=[self.hospede.pk])

        response = self.client.delete(url)

        self.assertEqual(response.status_code, 409)


    def test_35_listar_hospedes(self):
        response = self.client.get(reverse('hospede-list'))

        self.assertEqual(response.status_code, 200)

        hospedes = response.data

        if isinstance(hospedes, dict) and 'results' in hospedes:
            hospedes = hospedes['results']

        nomes = [hospede['nome'] for hospede in hospedes]

        self.assertIn('Carlos Souza', nomes)




