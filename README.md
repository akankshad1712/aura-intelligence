
<div align="center">

# ◈ AURA INTELLIGENCE

### AUTONOMOUS UNIFIED RISK & ANALYTICS INTELLIGENCE

**From raw operational data to explainable business decisions.**

An integrated retail intelligence platform that connects demand forecasting, anomaly detection, inventory risk analysis, human-authorized replenishment, and document-grounded business intelligence.

<br/>

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Analytics-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Tests](https://img.shields.io/badge/Tests-64_Passed-16A34A?style=for-the-badge)](#verification-and-quality)
[![Coverage](https://img.shields.io/badge/Coverage-99%25-0D9488?style=for-the-badge)](#verification-and-quality)

[**Repository**](https://github.com/akankshad1712/aura-intelligence)
&nbsp; · &nbsp;
[**API Reference**](http://127.0.0.1:8000/docs)
&nbsp; · &nbsp;
[**Author**](mailto:akankshadeshmukh308@gmail.com)

</div>

---

## 01 — The Intelligence Behind the Platform

Retail operations are shaped by interconnected questions:

- How much demand should each product expect?
- Which SKUs may face inventory pressure?
- Are recent sales or stock movements unusual?
- What replenishment quantity should be considered?
- Which internal business documents support an operational decision?

Traditional reporting often presents these signals separately.

**AURA Intelligence brings them into one analytical decision-support workflow.**

It processes historical sales and inventory observations, engineers predictive features, evaluates demand patterns, identifies anomalies, calculates inventory risk, and converts relevant findings into proposals that require human review.

> **Design principle:** Predict with evidence. Surface risk with context. Preserve human authority over business actions.

## 02 — Platform Overview

| Dimension | Implementation |
|---|---|
| Product | AURA Intelligence |
| Domain | Retail analytics and supply-chain intelligence |
| Application architecture | Python-based modular application |
| Backend | FastAPI |
| User interface | Streamlit |
| Forecasting | Random Forest Regression |
| Anomaly detection | Isolation Forest |
| Feature engineering | Pandas and NumPy |
| Risk intelligence | SKU-level inventory risk scoring |
| Knowledge retrieval | TF-IDF-based RAG |
| Persistence | SQLite and SQLAlchemy |
| Visualization | Plotly |
| Testing | Pytest |
| Automation | GitHub Actions workflow |
| Container configuration | Docker and Docker Compose |

## 03 — The Decision Intelligence Pipeline

AURA is organized around a sequence of analytical responsibilities rather than isolated model demonstrations.

```mermaid
flowchart TD
    A["Sales & Inventory Data"] --> B["Ingestion and Validation"]
    B --> C[("SQLite Persistence")]
    C --> D["Feature Engineering"]

    D --> E["Demand Forecasting"]
    D --> F["Anomaly Detection"]

    E --> G["Inventory Risk Intelligence"]
    F --> G

    G --> H["SKU Risk Register"]
    H --> I["Replenishment Proposal"]

    I --> J{"Human Authorization"}
    J -->|Approve| K["Approved Decision"]
    J -->|Reject| L["Rejected Decision"]

    M["Business Documents"] --> N["Text Processing"]
    N --> O["TF-IDF Retrieval"]
    O --> P["Grounded Knowledge Response"]

    G --> Q["FastAPI Services"]
    K --> Q
    L --> Q
    P --> Q

    Q --> R["Streamlit Dashboard"]

    classDef input fill:#172554,stroke:#60A5FA,color:#fff
    classDef process fill:#312E81,stroke:#A78BFA,color:#fff
    classDef model fill:#064E3B,stroke:#34D399,color:#fff
    classDef decision fill:#713F12,stroke:#FBBF24,color:#fff
    classDef output fill:#164E63,stroke:#22D3EE,color:#fff

    class A,M input
    class B,C,D,N process
    class E,F,G,H,O,P model
    class I,J,K,L decision
    class Q,R output
```

### Architectural boundaries

| Layer | Responsibility |
|---|---|
| Data layer | Ingestion, validation, persistence |
| Intelligence layer | Feature engineering, forecasting, anomaly detection |
| Risk layer | Inventory exposure assessment and SKU prioritization |
| Action layer | Proposal generation and human decisions |
| Knowledge layer | Document processing, retrieval, grounded answers |
| Interface layer | API access and interactive business dashboard |

The separation keeps prediction, interpretation, and operational authorization distinct.

## 04 — Core Intelligence Modules

### 01. Demand Forecasting Engine

**Purpose:** Estimate future SKU-level demand from historical observations.

Implemented capabilities:

- Random Forest regression.
- Calendar-based features.
- Lag-based demand features.
- Seven-period rolling statistics.
- Promotion indicator.
- Chronological holdout evaluation.

The forecasting workflow uses historical information to construct model inputs and evaluates predictions against a time-ordered holdout set.

### 02. Anomaly Detection Engine

**Purpose:** Identify observations that differ from learned operational patterns.

| Signal | Analytical use |
|---|---|
| Sales variation | Surface unusual demand behaviour |
| Price variation | Highlight unexpected price patterns |
| Inventory variation | Identify unusual stock observations |
| Anomaly output | Prioritize records for investigation |

An anomaly is an investigation signal, not automatic evidence of fraud or business failure.

### 03. Inventory Risk Intelligence

**Purpose:** Translate demand and stock information into SKU-level risk visibility.

Analytical dimensions include:

- Forecasted daily demand.
- Inventory availability.
- Supplier lead-time information.
- Estimated inventory coverage.
- Risk scoring and classification.
- Anomaly indicators.

**Output:** A structured inventory risk register designed to help prioritize operational review.

### 04. Human-Authorized Replenishment

**Purpose:** Connect analytical findings with controlled business decisions.

```mermaid
flowchart TD
    A["Inventory Risk Identified"] --> B["Create Replenishment Proposal"]
    B --> C["PENDING"]
    C --> D{"Reviewer Decision"}
    D -->|Approve| E["APPROVED"]
    D -->|Reject| F["REJECTED"]
    E --> G["Decision and Reviewer Recorded"]
    F --> G
```

| Capability | Behaviour |
|---|---|
| Proposal generation | Creates a suggested replenishment action |
| Pending queue | Presents proposals awaiting review |
| Approval | Records an approved decision |
| Rejection | Records a rejected decision |
| Decision context | Preserves reviewer information |

**Control boundary:** AURA proposes replenishment actions; it does not automatically place supplier purchase orders.

### 05. Business Knowledge Intelligence

**Purpose:** Make internal business documents searchable and useful during operational analysis.

Knowledge workflow:

1. Upload a supported TXT or Markdown document.
2. Process and divide content into manageable chunks.
3. Build a TF-IDF retrieval representation.
4. Retrieve context relevant to a question.
5. Compose an answer using the available evidence.
6. Return supporting source references.

| Component | Implementation |
|---|---|
| Input | TXT and Markdown |
| Processing | Text chunking |
| Retrieval | TF-IDF |
| Response | Grounded answer composition |
| Traceability | Retrieved source references |
| Optional language model | OpenAI-compatible API configuration |

The baseline retrieval workflow does not require an external language-model API key.

## 05 — Demonstration Results

The current demonstration uses a synthetic retail dataset.

### Dataset profile

| Measure | Observed value |
|---|---:|
| Sales records | 1,080 |
| Distinct SKUs | 6 |
| Units sold | 24,238 |
| Latest inventory units | 1,318 |

### Forecast evaluation

| Metric | Result |
|---|---:|
| Holdout observations | 208 |
| Random Forest MAE | 3.634 |
| Random Forest RMSE | 5.103 |
| Seasonal-naive MAE | 4.611 |

**Interpretation**

The Random Forest model achieved a lower MAE than the seasonal-naive baseline on this particular chronological holdout.

These results demonstrate a functioning evaluation pipeline on synthetic data. They do not establish production forecasting accuracy or guarantee performance on unseen commercial datasets.

### Inventory demonstration snapshot

| Indicator | Observed value |
|---|---:|
| Risk snapshots | 6 |
| Latest inventory total | 1,318 |
| High-risk SKUs | 0 |

Risk classifications depend on configured scoring logic. A zero high-risk count is not proof that every product has adequate inventory.

## 06 — REST API Surface

FastAPI exposes the principal workflows through versioned REST endpoints.

| Method | Endpoint | Responsibility |
|---|---|---|
| GET | `/health` | Service health |
| POST | `/api/v1/data/ingest` | Ingest sales and inventory CSV |
| GET | `/api/v1/data/quality` | Inspect data quality |
| POST | `/api/v1/models/train` | Train forecasting model |
| GET | `/api/v1/models/status` | Inspect model status |
| GET | `/api/v1/analytics/overview` | Retrieve business KPIs |
| POST | `/api/v1/analytics/refresh` | Refresh analytics |
| GET | `/api/v1/analytics/risks` | Retrieve inventory risk register |
| GET | `/api/v1/actions` | List replenishment proposals |
| POST | `/api/v1/actions/propose` | Create a proposal |
| POST | `/api/v1/actions/{id}/decision` | Approve or reject a proposal |
| POST | `/api/v1/knowledge/ingest` | Index a business document |
| POST | `/api/v1/knowledge/ask` | Submit a knowledge question |

Write operations require the configured `X-API-Key` authentication header.

Interactive Swagger documentation becomes available when the backend is running:

`http://127.0.0.1:8000/docs`

## 07 — Technology Architecture

| Technology | Engineering responsibility |
|---|---|
| Python | Core application development |
| FastAPI | API routing and request handling |
| Streamlit | Interactive analytics experience |
| Scikit-learn | Predictive and anomaly models |
| Pandas | Tabular transformation |
| NumPy | Numerical computation |
| SQLAlchemy | Database interaction |
| SQLite | Relational persistence |
| Plotly | Data visualization |
| TF-IDF | Document retrieval |
| Pytest | Automated verification |
| GitHub Actions | Workflow automation |
| Docker | Container configuration |

## 08 — Local Installation

### Requirements

- Python 3.11 or newer.
- Git.
- PowerShell, Command Prompt, or a Unix-like terminal.

### Step 1 — Clone the repository

```bash
git clone https://github.com/akankshad1712/aura-intelligence.git
cd aura-intelligence
```

### Step 2 — Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 — Configure environment variables

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Configure the values in `.env` according to your environment:

```env
AURA_API_KEY=replace-with-a-strong-random-secret
DATABASE_URL=sqlite:///./aura.db
MODEL_DIR=./artifacts
KNOWLEDGE_DIR=./knowledge
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
LOG_LEVEL=INFO
```

Use a strong private API key. Never commit `.env` or publish credentials.

### Step 5 — Generate demonstration data

```bash
python scripts/generate_demo_data.py
```

Generated dataset:

`data/demo_sales_inventory.csv`

### Step 6 — Start the backend

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Backend documentation:

`http://127.0.0.1:8000/docs`

### Step 7 — Launch the dashboard

Open a second terminal, activate the virtual environment, and execute:

```bash
streamlit run dashboard/Home.py
```

Dashboard address:

`http://localhost:8501`

### Step 8 — Execute the analytical workflow

1. Ingest the demonstration dataset.
2. Inspect data quality.
3. Train the forecasting model.
4. Refresh analytics.
5. Examine SKU-level inventory exposure.
6. Generate a replenishment proposal.
7. Approve or reject the proposal.
8. Upload a business document and submit a knowledge question.

## 09 — Input Data Contract

AURA expects sales and inventory observations in CSV format.

### Required fields

| Column | Expected information |
|---|---|
| `date` | Observation date |
| `sku` | Product identifier |
| `units_sold` | Quantity sold |
| `inventory_on_hand` | Available stock |
| `unit_price` | Selling price |
| `supplier_lead_days` | Supplier lead time |

### Optional fields

| Column | Purpose |
|---|---|
| `promotion` | Promotion indicator |
| `category` | Product classification |
| `supplier` | Supplier identifier |

Incoming records are validated, rejected rows are reported, and duplicate SKU/date observations are aggregated by the ingestion workflow.

## 10 — Repository Structure

```text
aura-intelligence/
│
├── app/
│   ├── api/
│   │   ├── deps.py
│   │   └── routes/
│   │       ├── actions.py
│   │       ├── analytics.py
│   │       ├── data.py
│   │       ├── knowledge.py
│   │       └── models.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logging.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── models.py
│   │
│   ├── ml/
│   │   ├── anomaly.py
│   │   ├── features.py
│   │   └── forecasting.py
│   │
│   ├── rag/
│   │   ├── answer.py
│   │   └── retrieval.py
│   │
│   ├── services/
│   │   ├── actions.py
│   │   ├── analytics.py
│   │   └── ingestion.py
│   │
│   └── main.py
│
├── dashboard/
│   └── Home.py
│
├── data/
├── artifacts/
├── knowledge/
├── scripts/
├── docs/
├── tests/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 11 — Verification and Quality

The latest local full-suite execution produced the following result:

| Verification measure | Result |
|---|---:|
| Tests collected | 64 |
| Tests passed | 64 |
| Tests failed | 0 |
| Total statement coverage | 99% |
| API route coverage | 100% |
| Service coverage | 100% |
| Database coverage | 100% |

Run the complete test suite:

```bash
python -m pytest -q
```

Run coverage analysis:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

The 99% figure is from the latest local coverage report. One defensive branch in the forecasting module remains uncovered.

A GitHub Actions workflow is included for automated checks. Its current status can be inspected here:

[![CI](https://github.com/akankshad1712/aura-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/akankshad1712/aura-intelligence/actions)

## 12 — Security and Decision Governance

AURA uses a human-controlled decision-support model.

| Concern | Current design |
|---|---|
| API access | API-key protection for write operations |
| Input integrity | CSV validation |
| Knowledge grounding | Retrieval-based context |
| Document handling | Supported file-type restrictions |
| Operational decisions | Human approval workflow |
| Credentials | Environment-based configuration |
| Decision traceability | Reviewer and decision context |

**Deployment boundary:** This repository is a portfolio implementation, not a certified enterprise production system.

A commercial deployment would require further work in identity management, role-based permissions, TLS, managed secrets, database migrations, monitoring, resilience, load testing, and security assessment.

## 13 — Engineering Roadmap

| Priority | Planned enhancement | Intended engineering value |
|---:|---|---|
| 01 | PostgreSQL and Alembic | More robust relational persistence |
| 02 | MLflow integration | Experiment and model lifecycle tracking |
| 03 | Rolling-origin backtesting | More comprehensive forecast evaluation |
| 04 | Model drift monitoring | Visibility into changing data patterns |
| 05 | Vector retrieval infrastructure | Scalable document search |
| 06 | Role-based access control | Granular authorization |
| 07 | Cloud deployment | Publicly accessible demonstration |
| 08 | Observability | Operational monitoring and diagnostics |

These are future improvements, not features claimed as completed.

## 14 — Engineering Perspective

AURA was developed to explore how multiple AI and software engineering components can cooperate around a practical operational problem.

The central engineering challenge is not simply producing a forecast. It is connecting data quality, predictive signals, risk interpretation, knowledge retrieval, API orchestration, and accountable human decisions into a coherent workflow.

The project demonstrates practical work across:

- Backend engineering and REST API design.
- Applied machine learning and feature engineering.
- Data processing and relational persistence.
- Anomaly detection and inventory analytics.
- Retrieval-Augmented Generation.
- Human-in-the-loop workflow design.
- Automated testing and code-quality measurement.
- Version control and CI workflow configuration.

## 15 — Project Author

<div align="center">

### AKANKSHA DESHMUKH

**AI / ML · Python Development · Data Intelligence**

Building practical software systems that connect analytical models with understandable, responsible business decisions.

[![Email](https://img.shields.io/badge/Email-akankshadeshmukh308%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:akankshadeshmukh308@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-akankshad1712-181717?style=for-the-badge&logo=github)](https://github.com/akankshad1712)

</div>

---

<div align="center">

### ◈ AURA INTELLIGENCE

**FORECAST THE DEMAND. DETECT THE EXPOSURE. EXPLAIN THE SIGNAL.**

*Intelligence is valuable when it leads to decisions that can be understood, reviewed, and trusted.*

**Designed and developed by Akanksha Deshmukh.**

</div>
