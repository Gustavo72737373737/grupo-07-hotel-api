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
   git clone https://github.com
   cd grupo-07-hotel-api
   ```

2. **Crie e ative o ambiente virtual:**
   * **Linux / macOS / Termux:**
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```
   * **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplique as migrations no banco de dados:**
   ```bash
   python manage.py migrate
   ```

5. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```
   A API ficará disponível em `http://127.0.0`.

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
