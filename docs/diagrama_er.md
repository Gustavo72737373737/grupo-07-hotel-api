# Diagrama Entidade-Relacionamento (ER) — Sistema de Hotel (Entrega 2)

Este documento descreve a modelagem relacional do aplicativo `reservas` implementada em `reservas/models.py`, contemplando as quatro entidades do domínio: **Hóspede**, **Quarto**, **Reserva** e **Pagamento**.

## Diagrama ER (Mermaid)

```mermaid
erDiagram
    HOSPEDE ||--o{ RESERVA : "realiza"
    QUARTO ||--o{ RESERVA : "recebe"
    RESERVA ||--o{ PAGAMENTO : "possui"

    HOSPEDE {
        bigint id PK
        varchar nome "max_length=120"
        varchar documento UK "max_length=20, unico"
        varchar telefone "max_length=15"
        varchar email "EmailField"
    }

    QUARTO {
        bigint id PK
        varchar numero UK "max_length=10, unico"
        varchar tipo "solteiro, casal ou suite"
        int capacidade "PositiveIntegerField >= 1"
        decimal diaria_base "Decimal(8,2) >= 0.00"
    }

    RESERVA {
        bigint id PK
        bigint hospede_id FK "HOSPEDE.id"
        bigint quarto_id FK "QUARTO.id"
        date data_entrada
        date data_saida
        decimal valor_diaria "Decimal(8,2)"
        varchar status "reservada, hospedado, finalizada ou cancelada"
    }

    PAGAMENTO {
        bigint id PK
        bigint reserva_id FK "RESERVA.id"
        decimal valor "Decimal(10,2) >= 0.00"
        varchar forma "dinheiro, cartao ou pix"
        datetime data_pagamento
        varchar status "pendente, pago ou estornado"
    }
```

## Chaves Estrangeiras

- `RESERVA.hospede_id` → `HOSPEDE.id`
- `RESERVA.quarto_id` → `QUARTO.id`
- `PAGAMENTO.reserva_id` → `RESERVA.id`

## Explicação das Cardinalidades

Todos os relacionamentos da modelagem são do tipo **um-para-muitos (`1:N`)**, implementados com `ForeignKey`. Não há relacionamentos muitos-para-muitos (`N:N`) nesta modelagem.

- **`HOSPEDE ||--o{ RESERVA` (`1:N`)**: um hóspede pode realizar zero ou várias reservas ao longo do tempo, enquanto cada reserva pertence obrigatoriamente a exatamente um hóspede.
- **`QUARTO ||--o{ RESERVA` (`1:N`)**: um quarto pode estar associado a zero ou várias reservas (em períodos distintos), enquanto cada reserva está vinculada obrigatoriamente a exatamente um quarto.
- **`RESERVA ||--o{ PAGAMENTO` (`1:N`)**: uma reserva pode possuir zero ou vários pagamentos (por exemplo, sinal e quitação ou parcelas), enquanto cada pagamento pertence obrigatoriamente a exatamente uma reserva.

## Relacionamentos e Integridade Referencial (`on_delete=PROTECT`)

| Origem (Model / Campo) | Destino (Model / PK) | Cardinalidade | `related_name` | `on_delete` | Comportamento Garantido |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Reserva.hospede` (`hospede_id`) | `Hospede.id` | `N:1` | `reservas` (`hospede.reservas`) | `PROTECT` | Impede a exclusão de um hóspede que possua reservas vinculadas |
| `Reserva.quarto` (`quarto_id`) | `Quarto.id` | `N:1` | `reservas` (`quarto.reservas`) | `PROTECT` | Impede a exclusão de um quarto que possua reservas vinculadas |
| `Pagamento.reserva` (`reserva_id`) | `Reserva.id` | `N:1` | `pagamentos` (`reserva.pagamentos`) | `PROTECT` | Impede a exclusão de uma reserva que possua pagamentos vinculados |

## Restrições e Validações Principais

- **`Quarto`**: `numero` único; `tipo` restrito às opções `solteiro`, `casal` e `suite`; `capacidade >= 1`; `diaria_base >= 0.00`; ordenação padrão por `["numero"]`.
- **`Hospede`**: `documento` único; `email` validado com `EmailField` (não único); ordenação padrão por `["nome", "id"]`.
- **`Reserva`**: `status` restrito às opções `reservada` (padrão), `hospedado`, `finalizada` e `cancelada`; ordenação padrão por `["-data_entrada", "-id"]`.
- **`Pagamento`**: `valor >= 0.00`; `forma` restrita às opções `dinheiro`, `cartao` e `pix`; `status` restrito às opções `pendente` (padrão), `pago` e `estornado`; ordenação padrão por `["-data_pagamento", "-id"]`.
