# Grupo 07 - Sistema de Reservas de Hotel

## Sobre o Projeto
API REST desenvolvida em Python com Django e Django REST Framework (DRF) para controlar as reservas de um hotel pequeno. O sistema permite cadastrar, listar, atualizar e cancelar reservas, além de realizar o check-in dos hóspedes validando datas e valores de diária.

## Integrantes do Grupo 07
* [Gustavo Macedo] - Integrador 
* [Lian Renata] - Modelagem
* [Paulo Benicio R Lima Junior] - API
* [Luiz Felipe] - Qualidade e Testes
* [Allan Roberto] - Documentação

## Tecnologias Utilizadas
* Python 3
* Django 6.1.3
* Django REST Framework 3.18.3
* SQLite (banco de dados padrão para desenvolvimento)

## Como Instalar e Rodar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Gustavo72737373737/grupo-07-hotel-api.git
   cd grupo-07-hotel-api
   ```

2. **Crie e ative o ambiente virtual:**
   * **Linux / macOS / Termux:**
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrations no banco de dados:**
   ```bash
   python manage.py migrate
   ```

5. **Crie um superusuário local para acessar o Django Admin:**
   ```bash
   python manage.py createsuperuser
   ```
   Faça este passo se quiser acessar o Admin. Digite a senha quando o comando pedir.

6. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```
   A API de reservas ficará disponível em `http://127.0.0.1:8000/api/reservas/`.
   Para acessar o Django Admin, abra `http://127.0.0.1:8000/admin/` e entre com o superusuário local. No painel, clique em **Reservas** para abrir a listagem.

## Estrutura do Modelo (Reserva)

| Campo | Tipo | Descrição |
| :--- | :--- | :--- |
| `id` | Integer | Identificador único gerado automaticamente |
| `hospede_nome` | String | Nome completo do hóspede (máx. 150 caracteres) |
| `numero_quarto` | Integer | Número do quarto reservado |
| `data_entrada` | Date | Data de check-in (`AAAA-MM-DD`) |
| `data_saida` | Date | Data de check-out (`AAAA-MM-DD`) |
| `valor_diaria` | Decimal | Valor da diária do quarto (maior que 0) |
| `status` | String | Status da reserva (`reservada`, `hospedado`, `finalizada`, `cancelada`) |

## Endpoints da API

### Rotas Principais (CRUD e Ações)

| Verbo | Rota | Descrição | Status de Sucesso |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/reservas/` | Lista todas as reservas (aceita filtros `?status=` e `?data_entrada=`) | `200 OK` |
| `POST` | `/api/reservas/` | Cadastra uma nova reserva | `201 Created` |
| `GET` | `/api/reservas/{id}/` | Exibe os detalhes de uma reserva específica | `200 OK` |
| `PUT` | `/api/reservas/{id}/` | Atualiza todos os dados de uma reserva existente | `200 OK` |
| `PATCH` | `/api/reservas/{id}/` | Atualiza parcialmente os dados de uma reserva | `200 OK` |
| `DELETE` | `/api/reservas/{id}/` | Remove uma reserva do sistema | `204 No Content` |
| `POST` | `/api/reservas/{id}/check_in/` | Realiza o check-in (muda status de `reservada` para `hospedado`) | `200 OK` |
| `GET` | `/api/reservas/resumo/` | Retorna a contagem total de reservas agrupadas por status | `200 OK` |

---

## Exemplos de Requisição e Resposta (JSON)

### 1. Listar Reservas (`GET /api/reservas/`)
* **Filtros disponíveis:** `GET /api/reservas/?status=reservada` ou `GET /api/reservas/?data_entrada=2026-12-10`
* **Resposta (`200 OK`):**
```json
[
  {
    "id": 1,
    "hospede_nome": "Joao Silva",
    "numero_quarto": 105,
    "data_entrada": "2026-12-10",
    "data_saida": "2026-12-15",
    "valor_diaria": "150.00",
    "status": "reservada"
  }
]
```

### 2. Criar Nova Reserva (`POST /api/reservas/`)
* **Corpo da Requisição:**
```json
{
  "hospede_nome": "Maria Silva",
  "numero_quarto": 203,
  "data_entrada": "2026-12-20",
  "data_saida": "2026-12-25",
  "valor_diaria": "320.00",
  "status": "reservada"
}
```
* **Resposta (`201 Created`):**
```json
{
  "id": 2,
  "hospede_nome": "Maria Silva",
  "numero_quarto": 203,
  "data_entrada": "2026-12-20",
  "data_saida": "2026-12-25",
  "valor_diaria": "320.00",
  "status": "reservada"
}
```

### 3. Detalhar Reserva (`GET /api/reservas/2/`)
* **Resposta (`200 OK`):**
```json
{
  "id": 2,
  "hospede_nome": "Maria Silva",
  "numero_quarto": 203,
  "data_entrada": "2026-12-20",
  "data_saida": "2026-12-25",
  "valor_diaria": "320.00",
  "status": "reservada"
}
```

### 4. Substituir Reserva Completa (`PUT /api/reservas/2/`)
* **Corpo da Requisição:**
```json
{
  "hospede_nome": "Maria Silva Santos",
  "numero_quarto": 206,
  "data_entrada": "2026-12-21",
  "data_saida": "2026-12-26",
  "valor_diaria": "350.00",
  "status": "reservada"
}
```
* **Resposta (`200 OK`):**
```json
{
  "id": 2,
  "hospede_nome": "Maria Silva Santos",
  "numero_quarto": 206,
  "data_entrada": "2026-12-21",
  "data_saida": "2026-12-26",
  "valor_diaria": "350.00",
  "status": "reservada"
}
```

### 5. Atualizar Parcialmente (`PATCH /api/reservas/2/`)
* **Corpo da Requisição:**
```json
{
  "numero_quarto": 202
}
```
* **Resposta (`200 OK`):**
```json
{
  "id": 2,
  "hospede_nome": "Maria Silva Santos",
  "numero_quarto": 202,
  "data_entrada": "2026-12-21",
  "data_saida": "2026-12-26",
  "valor_diaria": "350.00",
  "status": "reservada"
}
```

### 6. Excluir Reserva (`DELETE /api/reservas/2/`)
* **Resposta (`204 No Content`):** *(Sem corpo de resposta)*

### 7. Realizar Check-in (`POST /api/reservas/1/check_in/`)
* **Corpo da Requisição:** *(Vazio)*
* **Resposta de Sucesso (`200 OK`):**
```json
{
  "mensagem": "Check-in realizado com sucesso!"
}
```
* **Resposta de Erro (`400 Bad Request` - quando status não é `reservada`):**
```json
{
  "erro": "Não é possível realizar o check-in desta reserva."
}
```

### 8. Resumo das Reservas (`GET /api/reservas/resumo/`)
* **Resposta (`200 OK`):**
```json
{
  "total": 5,
  "reservadas": 2,
  "hospedados": 1,
  "finalizadas": 1,
  "canceladas": 1
}
```

---

## Validações e Tratamento de Erros
* **Data inválida (`400 Bad Request`):** Se `data_saida` for anterior ou igual à `data_entrada`:
  ```json
  {
    "data_saida": [
      "A data de saída deve ser posterior à data de entrada."
    ]
  }
  ```
* **Diária inválida (`400 Bad Request`):** Se `valor_diaria` for menor ou igual a zero:
  ```json
  {
    "valor_diaria": [
      "O valor da diária deve ser maior que zero."
    ]
  }
  ```
* **Recurso não encontrado (`404 Not Found`):** Ao consultar, atualizar, excluir ou fazer check-in de um `id` inexistente.
* **Método não permitido (`405 Method Not Allowed`):** Ao tentar `DELETE` na rota de listagem `/api/reservas/` ou `GET` na rota `/api/reservas/{id}/check_in/`.

---

## Testes e Coleção de Requisições
* **Testes Automatizados:** O projeto conta com 30 testes unitários e de integração cobrindo CRUD, validações, filtros, check-in e status codes (100% aprovados). Para executar:
  ```bash
  python manage.py test reservas -v 2
  ```
* **Relatório e Coleção Postman:** Os detalhes completos da bateria de testes estão disponíveis em `RELATORIO_TESTES.md` e a coleção pronta para importação no Postman está salva na raiz do repositório como `Hotel_API.postman_collection.json`.
