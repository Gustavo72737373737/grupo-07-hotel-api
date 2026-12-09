# Grupo 07 - Sistema de Reservas de Hotel (Entrega 2)

## Sobre o Projeto
API REST desenvolvida em Python com Django e Django REST Framework (DRF) para controlar as operações de um hotel pequeno. Na Entrega 2, o sistema evoluiu para utilizar banco de dados **MySQL 8.0 em Docker** e passou a gerenciar cadastros próprios de **Quartos**, **Hóspedes** e **Pagamentos**, todos integrados ao controle de **Reservas** com regras de integridade referencial.

## Integrantes do Grupo 07
* [Gustavo Macedo] - Integrador
* [Lian Renata] - Modelagem
* [Paulo Benicio R Lima Junior] - API
* [Luiz Felipe] - Qualidade e Testes
* [Allan Roberto] - Documentação

## Tecnologias Utilizadas
* Python 3
* Django 5.2.20
* Django REST Framework 3.18.3
* MySQL 8.0 (executado via Docker e Docker Compose)
* `mysqlclient` e `python-dotenv`

## Como Instalar e Rodar o Projeto (Do Zero)

1. **Clone o repositório:**
   `git clone https://github.com`
   `cd grupo-07-hotel-api`

2. **Configure as variáveis de ambiente:**
   Copie o arquivo de exemplo para criar o seu arquivo `.env` local:
   * **Linux / macOS / Git Bash:** `cp .env.example .env`
   * **Windows (CMD / PowerShell):** `copy .env.example .env`

3. **Suba o banco de dados MySQL com Docker:**
   `docker compose up -d`
   *(Aguarde alguns segundos e confirme se o contêiner `mysql-desafio` está com status `healthy` usando `docker ps`).*

4. **Crie e ative o ambiente virtual:**
   * **Linux / macOS / Termux:** `python -m venv venv && source venv/bin/activate`
   * **Windows (PowerShell):** `python -m venv venv; .\venv\Scripts\Activate.ps1`

5. **Instale as dependências:**
   `pip install -r requirements.txt`

6. **Aplique as migrations no banco MySQL:**
   `python manage.py migrate`

7. **Crie um superusuário local para acessar o Django Admin (opcional):**
   `python manage.py createsuperuser`
   *(Digite a senha quando o comando pedir; nunca salve senhas no README).*

8. **Inicie o servidor de desenvolvimento:**
   `python manage.py runserver`
   * A API ficará disponível em `http://127.0.0`.
   * O painel Django Admin ficará disponível em `http://127.0.0`.
