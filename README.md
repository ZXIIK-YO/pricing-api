# Pricing API (FastAPI + SQL)

API REST simples e bem estruturada para cadastro de produtos e cálculo automático de preço final a partir de custo e margem.  
Projeto pensado para demonstrar fundamentos de backend: rotas REST, validação, camada de serviço, persistência em banco e testes automatizados.

---

## Visão geral

### O que esta API faz
- Cadastra produtos com `name`, `cost` e `margin`
- Calcula automaticamente `final_price = cost * (1 + margin/100)`
- Salva e lista produtos persistidos em banco SQL

### Por que este projeto é relevante
Mostra capacidade de trabalhar com:
- Python (FastAPI)
- SQL (persistência com SQLAlchemy)
- Modelagem de dados
- Separação por camadas (routes/services/models)
- Testes automatizados (pytest)
- Estrutura de projeto profissional e fácil de escalar

---

## Stack
- Python 3.10+
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- Pytest
- SQLite (padrão, fácil de rodar localmente)

---

## Estrutura do projeto

```
pricing-api/
│
├── app/
│   ├── main.py         # Inicialização do FastAPI + criação de tabelas
│   ├── database.py     # Engine, Session e Base
│   ├── models.py       # Modelos SQLAlchemy
│   ├── schemas.py      # Schemas Pydantic (request/response)
│   ├── services.py     # Regras de negócio (cálculo de preço)
│   └── routes.py       # Endpoints e dependências
│
├── tests/
│   └── test_pricing.py # Testes unitários
│
├── requirements.txt
└── README.md
```

---

## Como rodar localmente

### 1) Clonar o repositório
```bash
git clone https://github.com/ZXIIK-YO/pricing-api.git
cd pricing-api
```

### 2) Criar e ativar ambiente virtual (recomendado)

Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux / macOS
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3) Instalar dependências
```bash
pip install -r requirements.txt
```

### 4) Subir a API
```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:
- Swagger UI: http://127.0.0.1:8000/docs  
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

---

## Endpoints

### Criar produto
POST /products

Body (JSON):
```json
{
    "name": "Cimento CP II",
    "cost": 100.0,
    "margin": 25.0
}
```

Response (exemplo):
```json
{
    "id": 1,
    "name": "Cimento CP II",
    "cost": 100.0,
    "margin": 25.0,
    "final_price": 125.0
}
```

### Listar produtos
GET /products

Response (exemplo):
```json
[
    {
        "id": 1,
        "name": "Cimento CP II",
        "cost": 100.0,
        "margin": 25.0,
        "final_price": 125.0
    }
]
```

---

## Banco de dados

Por padrão o projeto usa SQLite e cria um arquivo local:
```
pricing.db
```

As tabelas são criadas automaticamente na primeira execução via:
```python
Base.metadata.create_all(bind=engine)  # em app/main.py
```

Se quiser migrar para PostgreSQL/MySQL depois, a base do projeto já está pronta (basta trocar a DATABASE_URL e dependências).

---

## Regras de negócio

A regra central está isolada em `app/services.py`:

```python
calculate_price(cost, margin)
# final_price = cost * (1 + margin / 100)
```

Isso é proposital: facilita testes, manutenção e evolução (impostos, descontos, precificação por região etc).

---

## Testes

Rodar testes:
```bash
pytest -q
```

Teste existente:
- Valida o cálculo do preço final.

Você pode expandir para:
- Testes de integração das rotas
- Casos inválidos (cost negativo, margin negativa, etc)
- Performance e carga

---

## Próximos upgrades (para ficar acima da média)

Se quiser evoluir o projeto para “nível entrevista”, implemente:
- Validações mais fortes
    - impedir cost <= 0
    - impedir margin < 0
- CRUD completo
    - GET /products/{id}
    - PUT /products/{id}
    - DELETE /products/{id}
- Autenticação
    - JWT simples para proteger endpoints
- Deploy
    - Render, Railway ou Azure App Service
- Observabilidade
    - logging estruturado
    - métricas básicas

---

## Licença

Projeto educacional para portfólio e demonstração de habilidades.