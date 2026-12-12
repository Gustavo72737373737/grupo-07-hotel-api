# Grupo 07 - Sistema de Reservas de Hotel (Entrega 2)

## Sobre o Projeto
API REST desenvolvida em Python com Django e Django REST Framework (DRF) para controlar as operações de um hotel pequeno. Na Entrega 2, o sistema evoluiu para utilizar banco de dados **MySQL 8.0 em Docker** e passou a gerenciar cadastros próprios de **Quartos**, **Hóspedes** e **Pagamentos**, todos integrados ao controle de **Reservas** com regras de integridade referencial.

## Integrantes do Grupo 07
* [Gustavo Macedo] - Líder / Integrador
* [Lian Renata] - Modelagem
* [Paulo Benicio R Lima Junior] - API
* [Luis Felipe] - Qualidade e Testes
* [Allan Roberto] - Documentação

## Tecnologias Utilizadas
* Python 3
* Django 5.2.20
* Django REST Framework 3.18.3
* MySQL 8.0 (executado via Docker e Docker Compose)
* `mysqlclient` e `python-dotenv`

## Como Instalar e Rodar o Projeto (Do Zero)

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd grupo-07-hotel-api
   ```

2. **Configure as variáveis de ambiente:**
   Copie o arquivo de exemplo para criar o seu arquivo `.env` local:
   * **Linux / macOS / Git Bash:**
     ```bash
     cp .env.example .env
     ```
   * **Windows (CMD / PowerShell):**
     ```powershell
     copy .env.example .env
     ```

3. **Suba o banco de dados MySQL com Docker:**
   ```bash
   docker compose up -d
   ```
   *(Aguarde alguns segundos e confirme se o contêiner `mysql-desafio` está com status `healthy` usando `docker ps`).*

4. **Crie e ative o ambiente virtual:**
   * **Linux / macOS:**
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```
   * **Windows:**
     ```powershell
     python -m venv venv
     venv\Scripts\activate.ps1
     ```

5. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

6. **Aplique as migrations no banco MySQL:**
   ```bash
   python manage.py migrate
   ```

7. **Crie um superusuário para acessar o painel Admin (opcional):**
   ```bash
   python manage.py createsuperuser
   ```

8. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```
   
  * A API ficará disponível em `http://127.0.0`.
    O painel Django Admin ficará disponível em `http://127.0.0`.
   ---

## Modelagem do Banco de Dados

### Diagrama Entidade-Relacionamento (ER)

```mermaid
erDiagram
    HOSPEDE ||--o{ RESERVA : realiza
    QUARTO ||--o{ RESERVA : ocupa
    RESERVA ||--o{ PAGAMENTO : possui

    HOSPEDE {
        int id PK
        string nome
        string documento UK
        string telefone
        string email
    }

    QUARTO {
        int id PK
        int numero UK
        string tipo
        int capacidade
        decimal diaria_base
    }

    RESERVA {
        int id PK
        int hospede_id FK
        int quarto_id FK
        date data_entrada
        date data_saida
        decimal valor_diaria
        string status
    }

    PAGAMENTO {
        int id PK
        int reserva_id FK
        decimal valor
        string forma
        date data_pagamento
        string status
    }
```

### Entidades, Campos e Relacionamentos

| Entidade | Campos Principais | Relacionamento | `on_delete` e Motivo |
| :--- | :--- | :--- | :--- |
| **`Quarto`** | `id`, `numero` (`unique`), `tipo` (`solteiro`, `casal`, `suite`), `capacidade`, `diaria_base` | Entidade pai de `Reserva` (`1:N`) | — |
| **`Hospede`** | `id`, `nome`, `documento` (`unique`), `telefone`, `email` | Entidade pai de `Reserva` (`1:N`) | — |
| **`Reserva`** | `id`, `hospede` (FK), `quarto` (FK), `data_entrada`, `data_saida`, `valor_diaria`, `status` | Pertence a `Hospede` e `Quarto` (`N:1`); pai de `Pagamento` (`1:N`) | `PROTECT` em `hospede` e `quarto` para impedir a exclusão de um hóspede ou quarto que possua reservas vinculadas no histórico |
| **`Pagamento`** | `id`, `reserva` (FK), `valor`, `forma` (`dinheiro`, `cartao`, `pix`), `data_pagamento`, `status` (`pendente`, `pago`, `estornado`) | Pertence a `Reserva` (`N:1`) | `PROTECT` em `reserva` para evitar que uma reserva com pagamentos registrados seja apagada acidentalmente |
