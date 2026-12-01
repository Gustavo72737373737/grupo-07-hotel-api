Relatório de Qualidade — Grupo 07: Hotel

Responsável: Luis Felipe Sampaio Frazão

1. Objetivo

Verificar o funcionamento da API REST de reservas do hotel, garantindo o atendimento aos requisitos do desafio de Django e Django REST Framework.

2. Ferramentas utilizadas

Python

Django

Django REST Framework

SQLite

Visual Studio Code

Git e GitHub

APITestCase

3. Metodologia

Inicialmente, foi realizada uma revisão do código e da estrutura do projeto. Em seguida, foram realizados testes manuais através da interface do Django REST Framework e implementados 30 testes automatizados no arquivo reservas/tests.py.

4. Resultados dos testes automatizados

Categoria

Executados

Aprovados

CRUD

7

7

Validações dos dados

9

9

Filtros e rota auxiliar

6

6

Regra de negócio do check-in

5

5

Erros HTTP

3

3

Total

30

30

Taxa de aprovação: 100%.

Falhas: 0.

Erros: 0.

Tempo de execução registrado: 0,070 segundos.

5. Como executar os testes

Com o ambiente virtual ativado e as dependências instaladas, executar:

python manage.py test reservas -v 2

6. Coleção Postman

Foi adicionada ao repositório uma coleção de requisições para facilitar a reprodução dos testes manuais dos endpoints. A execução integral dessa coleção ainda está pendente.

7. Recomendações

Recomenda-se verificar adicionalmente o comportamento do filtro quando uma data de entrada inválida é informada, garantindo o tratamento adequado de possíveis erros.

8. Conclusão

Todos os 30 testes automatizados foram executados com sucesso, sem falhas ou erros. Os resultados demonstram que a API atende aos cenários avaliados de CRUD, validação de dados, filtros, códigos de resposta HTTP e regra de negócio do check-in.