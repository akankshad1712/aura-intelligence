# AURA Intelligence
**Autonomous Unified Risk & Analytics Intelligence Platform**

A production-minded portfolio project for retail and supply-chain analytics. AURA ingests sales and inventory data, validates it, trains a demand-forecasting model, detects unusual demand/inventory patterns, calculates stockout risk, and answers questions over uploaded business documents using retrieval-augmented generation (RAG).

> This repository is a working portfolio implementation, not a claim of production deployment or enterprise certification. The included CSV is deterministic demo data, not real customer data. Replace it with an authorized dataset before making business-performance claims.

## What is implemented

- CSV ingestion with schema checks, data-quality reporting and persistence in SQLite.
- Feature engineering and RandomForest demand forecasting.
- IsolationForest anomaly detection.
- Inventory risk scoring with explainable contributing factors.
- TF-IDF document retrieval and grounded answers with source references.
- Optional OpenAI-compatible LLM answer generation (disabled unless configured).
- Human approval workflow for proposed replenishment actions; no automatic purchasing.
- FastAPI service, Streamlit dashboard, Docker Compose, tests and CI workflow.
- API-key protection for write endpoints, structured logging and health checks.

## Architecture

```mermaid
flowchart TD
  A[CSV sales / inventory] --> B[Ingestion & validation]
  B --> C[(SQLite operational store)]
  C --> D[Feature engineering]
  D --> E[Demand forecasting]
  D --> F[Anomaly detection]
  E --> G[Inventory risk engine]
  F --> G
  H[PDF/TXT/MD business documents] --> I[Text chunking & TF-IDF index]
  I --> J[RAG question answering]
  G --> K[Replenishment proposal]
  J --> L[Business intelligence API]
  K --> M[Human approval queue]
  G --> N[Streamlit dashboard]
```

## Quick start (local)

Requirements: Python 3.11+.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
python scripts/generate_demo_data.py
uvicorn app.main:app --reload
```

In another terminal:

```bash
streamlit run dashboard/Home.py
```

- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health
- Dashboard: http://localhost:8501

The demo CSV is at `data/demo_sales_inventory.csv`. Upload it from the dashboard or use:

```bash
curl -X POST "http://localhost:8000/api/v1/data/ingest" \
  -H "X-API-Key: change-me" \
  -F "file=@data/demo_sales_inventory.csv"
```

Then train and score:

```bash
curl -X POST http://localhost:8000/api/v1/models/train -H "X-API-Key: change-me"
curl -X POST http://localhost:8000/api/v1/analytics/refresh -H "X-API-Key: change-me"
```

## Expected CSV schema

Required columns:

| Column | Type | Meaning |
|---|---|---|
| date | YYYY-MM-DD | Transaction date |
| sku | string | Product identifier |
| units_sold | non-negative number | Daily units sold |
| inventory_on_hand | non-negative number | Available stock |
| unit_price | positive number | Selling price |
| supplier_lead_days | non-negative number | Supplier lead time |

Optional: `promotion` (0/1), `category`, `supplier`.

AURA groups by SKU and date. Duplicate SKU/date rows are aggregated. Invalid rows are reported and excluded.

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| POST | `/api/v1/data/ingest` | Upload and validate CSV |
| GET | `/api/v1/data/quality` | Latest data quality report |
| POST | `/api/v1/models/train` | Train demand model |
| GET | `/api/v1/models/status` | Model metadata |
| GET | `/api/v1/analytics/overview` | KPI summary |
| POST | `/api/v1/analytics/refresh` | Recompute forecasts, anomalies and risks |
| GET | `/api/v1/analytics/risks` | Ranked SKU risks |
| POST | `/api/v1/actions/propose` | Create replenishment proposal |
| GET | `/api/v1/actions` | List proposals |
| POST | `/api/v1/actions/{id}/decision` | Approve/reject proposal |
| POST | `/api/v1/knowledge/ingest` | Ingest TXT/MD knowledge file |
| POST | `/api/v1/knowledge/ask` | Ask grounded RAG question |

Write endpoints require `X-API-Key`. Set `AURA_API_KEY` in `.env`.

## Machine-learning methodology

- **Forecasting:** RandomForestRegressor using lag features, rolling means, calendar fields and promotion indicator. A chronological holdout is used; random train/test splitting is intentionally avoided for time series.
- **Anomaly detection:** IsolationForest on demand, price and inventory-derived features. Anomaly output is a review signal, not proof of fraud or error.
- **Risk scoring:** Transparent weighted score using forecast demand during supplier lead time, available inventory, demand variability and anomaly signal.
- **Evaluation:** MAE and RMSE on a chronological holdout. A baseline comparison is included in model metadata.

The demo dataset is small and synthetic. Metrics on it are for pipeline validation only, not evidence of real-world predictive performance.

## RAG methodology

Documents are chunked and indexed with TF-IDF. Retrieved chunks are passed to the answer composer with source identifiers. Without an API key, AURA returns extractive, source-grounded context. With `OPENAI_API_KEY`, the optional LLM layer produces an answer constrained to the retrieved context. If context is insufficient, the system says so.

## Security and operational notes

- Change the default API key before exposing the service.
- Do not upload confidential, personal or regulated data to an unapproved environment.
- API key authentication is a portfolio baseline; production deployments should use an identity provider/OAuth2, secret manager, TLS termination, network policies and managed databases.
- Approval actions are recorded with actor and timestamp. AURA never places purchase orders.
- Add migrations, distributed tracing, role-based identity and a managed vector store before production use.

## Repository layout

```text
aura-intelligence/
├── app/
│   ├── api/routes/
│   ├── core/
│   ├── db/
│   ├── ml/
│   ├── rag/
│   ├── services/
│   └── main.py
├── dashboard/
├── data/
├── docs/
├── scripts/
├── tests/
├── .github/workflows/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Roadmap for a stronger engineering portfolio

1. Replace SQLite with PostgreSQL and Alembic migrations.
2. Add MLflow experiment tracking and model registry.
3. Add scheduled retraining and drift monitoring.
4. Add Azure Blob Storage, Azure Container Apps/AKS and Azure OpenAI.
5. Add tenant-aware RBAC using an identity provider.
6. Add contract tests, load tests and OpenTelemetry tracing.
7. Evaluate forecasts against seasonal-naive and moving-average baselines on a real, licensed dataset.

## Resume use

Only describe features you have run, tested and can explain. Do not claim Azure deployment, real enterprise customers, production scale or accuracy percentages unless you have independently implemented and measured them.
