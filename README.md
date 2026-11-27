 <div align="center">

# ◈ AURA INTELLIGENCE

### AUTONOMOUS UNIFIED RISK & ANALYTICS INTELLIGENCE

**Turn business data into intelligent decisions.**

An AI-powered retail and supply-chain intelligence platform combining demand forecasting, anomaly detection, inventory risk analytics, human-reviewed replenishment, and grounded business knowledge.

<br/>

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Enabled-8B5CF6?style=for-the-badge)]()
[![RAG](https://img.shields.io/badge/RAG-Grounded%20AI-06B6D4?style=for-the-badge)]()

<br/>

**[Explore Repository](https://github.com/akankshad1712/aura-intelligence) · [API Documentation](http://localhost:8000/docs) · [Architecture](docs/ARCHITECTURE.md)**

</div>

---

## ◈ THE IDEA

Retail businesses generate sales and inventory data every day. But raw data alone cannot tell a business:

- Which products may run out of stock?
- How much demand should be expected?
- Which sales or inventory patterns look unusual?
- When should replenishment be considered?
- What do internal inventory policies and supplier documents recommend?

**AURA Intelligence connects these questions into one decision-support workflow.**

It transforms historical sales, inventory signals, machine-learning predictions, and business documents into understandable insights and human-reviewed replenishment proposals.

> **Core philosophy:** Predict intelligently. Explain clearly. Keep business decisions under human control.

---

## ◈ PROJECT AT A GLANCE

| Dimension | Details |
|---|---|
| Project | AURA Intelligence |
| Category | AI / ML / Business Intelligence |
| Domain | Retail analytics and supply-chain intelligence |
| Backend | Python + FastAPI |
| Dashboard | Streamlit |
| Forecasting | Random Forest Regressor |
| Anomaly detection | Isolation Forest |
| Inventory analytics | Explainable risk scoring |
| Knowledge intelligence | TF-IDF + Retrieval-Augmented Generation |
| Database | SQLite |
| API architecture | REST |
| Deployment support | Docker + Docker Compose configuration |
| Testing | Pytest + GitHub Actions workflow |
| Data | Synthetic demonstration dataset |
| Version | 1.0.0 |

## ◈ WHY AURA IS DIFFERENT

| Conventional approach | AURA Intelligence |
|---|---|
| Static sales reports | Forecast-driven demand insights |
| Manual stock monitoring | SKU-level inventory risk analysis |
| Unexplained alerts | Risk scores with contributing signals |
| Isolated anomaly checks | Demand and inventory anomaly detection |
| Manual policy searching | Document-grounded RAG assistant |
| Uncontrolled replenishment | Human-reviewed action proposals |
| Disconnected tools | Unified analytics workflow |

AURA is designed around a complete decision-support cycle rather than a collection of disconnected ML models.

---

## ◈ SYSTEM ARCHITECTURE

The platform separates data processing, machine-learning intelligence, document retrieval, and human approval into independent stages.

```mermaid
flowchart TD
    A["📊 SALES & INVENTORY CSV"] --> B["Data Ingestion & Validation"]
    B --> C[("SQLite Database")]

    C --> D["Feature Engineering"]

    D --> E["Demand Forecasting<br/>Random Forest"]
    D --> F["Anomaly Detection<br/>Isolation Forest"]

    E --> G["Inventory Risk Engine"]
    F --> G

    G --> H["SKU Risk Register"]
    H --> I["Replenishment Proposal"]

    I --> J{"Human Review"}
    J -->|Approved| K["Approved Proposal"]
    J -->|Rejected| L["Rejected Proposal"]

    M["📄 Business Documents<br/>TXT / MD"] --> N["Text Processing & TF-IDF"]
    N --> O["RAG Retrieval"]
    O --> P["Grounded Answer + Sources"]

    G --> Q["FastAPI REST Services"]
    P --> Q
    K --> Q
    L --> Q

    Q --> R["Streamlit Intelligence Dashboard"]

    classDef source fill:#172554,stroke:#60A5FA,color:#FFFFFF,stroke-width:2px
    classDef processing fill:#312E81,stroke:#A78BFA,color:#FFFFFF,stroke-width:2px
    classDef intelligence fill:#064E3B,stroke:#34D399,color:#FFFFFF,stroke-width:2px
    classDef human fill:#713F12,stroke:#FBBF24,color:#FFFFFF,stroke-width:2px
    classDef output fill:#164E63,stroke:#22D3EE,color:#FFFFFF,stroke-width:2px

    class A,M source
    class B,C,D,N processing
    class E,F,G,H,O,P intelligence
    class I,J,K,L human
    class Q,R output
```

### Architecture principles

1. **Separation of concerns:** Forecasting, anomaly detection, document retrieval, and approval are separate responsibilities.
2. **Data validation first:** Uploaded data is checked before analytical processing.
3. **Explainable risk:** Inventory decisions use identifiable risk signals.
4. **Grounded answers:** Business questions use retrieved document context and source references.
5. **Human authority:** ML recommendations do not automatically execute purchasing decisions.

---

## ◈ CORE INTELLIGENCE MODULES

### 01 — Demand Forecasting Engine

<sub>FORECASTING · MACHINE LEARNING</sub>

Predicts future SKU-level demand using historical sales patterns and engineered time-series features.

**Implemented methodology**

- Random Forest Regression.
- Historical lag features.
- Rolling demand averages.
- Calendar-based features.
- Promotion indicator.
- Chronological holdout evaluation.

**Why it matters:** Better visibility into expected demand helps businesses evaluate future inventory requirements.

### 02 — Anomaly Detection Engine

<sub>UNUSUAL PATTERN DETECTION</sub>

Uses Isolation Forest to identify unusual patterns in sales, pricing, and inventory-related features.

| Signal | Analytical purpose |
|---|---|
| Demand variation | Identify unusual sales behaviour |
| Price variation | Detect unexpected price patterns |
| Inventory variation | Highlight unusual stock signals |
| Anomaly indicator | Flag records for further review |

An anomaly is a review signal, not automatic proof of fraud or an operational error.

### 03 — Inventory Risk Intelligence

<sub>STOCKOUT RISK · SKU ANALYTICS</sub>

Combines demand forecasts, inventory availability, supplier lead time, variability, and anomaly signals.

**Analytical outputs**

- SKU-level forecasted daily demand.
- Estimated days of inventory cover.
- Inventory risk score.
- Risk classification.
- Anomaly indicator.
- Ranked inventory risk register.

The objective is to identify inventory that may require management attention before a potential stockout.

### 04 — Human-Reviewed Replenishment

<sub>DECISION SUPPORT · CONTROLLED ACTIONS</sub>

Converts inventory insights into proposed replenishment actions.

```mermaid
flowchart TD
    A["Inventory Risk Identified"] --> B["Generate Replenishment Proposal"]
    B --> C["Proposal Status: PENDING"]
    C --> D{"Human Reviewer"}
    D -->|Approve| E["APPROVED"]
    D -->|Reject| F["REJECTED"]
    E --> G["Decision Recorded"]
    F --> G

    classDef pending fill:#78350F,stroke:#FBBF24,color:#FFFFFF
    classDef approved fill:#064E3B,stroke:#34D399,color:#FFFFFF
    classDef rejected fill:#7F1D1D,stroke:#F87171,color:#FFFFFF

    class C pending
    class E approved
    class F rejected
```

| Capability | Behaviour |
|---|---|
| Proposal generation | Creates a replenishment recommendation |
| Pending queue | Displays proposals awaiting review |
| Approval | Records an approved decision |
| Rejection | Records a rejected decision |
| Audit context | Stores reviewer and decision information |

**Important:** AURA does not automatically place purchase orders. Human authorization remains essential.

### 05 — Business Knowledge Intelligence (RAG)

<sub>RETRIEVAL-AUGMENTED GENERATION · DOCUMENT GROUNDED AI</sub>

A business knowledge assistant that answers questions using uploaded business documents.

**Knowledge workflow**

1. Upload a TXT or MD business document.
2. Process and split the document into text chunks.
3. Create a TF-IDF retrieval index.
4. Retrieve relevant document context.
5. Compose an answer grounded in retrieved content.
6. Return source references with the answer.

| Component | Technology |
|---|---|
| Document processing | Text chunking |
| Retrieval | TF-IDF |
| Knowledge index | Local retrieval |
| Answer generation | Grounded answer composer |
| Optional language model | OpenAI-compatible API |
| Source traceability | Retrieved source references |

The baseline retrieval workflow can operate without an external LLM API key. An optional LLM layer can be configured for answer composition.

---

## ◈ TECHNOLOGY STACK

| Layer | Technology | Role |
|---|---|---|
| Programming | Python | Application development |
| Backend | FastAPI | REST API services |
| Dashboard | Streamlit | Interactive analytics interface |
| Data handling | Pandas, NumPy | Data processing |
| Machine learning | Scikit-learn | Forecasting and anomaly detection |
| Visualization | Plotly | Interactive charts |
| Knowledge retrieval | TF-IDF | Document search |
| Persistence | SQLite, SQLAlchemy | Data storage and ORM |
| API communication | Requests | Dashboard-to-backend communication |
| Containerization | Docker | Container configuration |
| Testing | Pytest | Automated tests |
| CI | GitHub Actions | Continuous integration workflow |
| Version control | Git, GitHub | Source control |

---

## ◈ DEMONSTRATION RESULTS

The current synthetic demonstration dataset contains:

<div align="center">

| 1,080 | 6 | 24,238 | 1,318 |
|:---:|:---:|:---:|:---:|
| Sales records | SKUs | Units sold | Latest inventory units |

</div>

### Forecast model evaluation

A chronological holdout evaluation was performed on the demonstration data.

| Evaluation metric | Result |
|---|---:|
| Holdout observations | 208 |
| Mean Absolute Error (MAE) | 3.634 |
| Root Mean Squared Error (RMSE) | 5.103 |
| Seasonal-naive MAE | 4.611 |

<sub>Results are from the synthetic demonstration dataset. The lower MAE compared with the seasonal-naive baseline is encouraging for pipeline validation, but it does not establish real-world forecasting performance.</sub>

### Inventory analytics snapshot

The dashboard's current demonstration snapshot reports:

| KPI | Observed value |
|---|---:|
| High-risk SKUs | 0 |
| Risk snapshots | 6 |
| Latest inventory total | 1,318 |

Risk classifications depend on the configured risk-scoring logic. A zero high-risk count should not be interpreted as proof that every SKU has sufficient stock.

---

## ◈ API REFERENCE

FastAPI exposes the platform's functionality through REST endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/v1/data/ingest` | Ingest sales and inventory CSV |
| GET | `/api/v1/data/quality` | Retrieve data quality report |
| POST | `/api/v1/models/train` | Train forecasting model |
| GET | `/api/v1/models/status` | Retrieve model status |
| GET | `/api/v1/analytics/overview` | Retrieve business KPIs |
| POST | `/api/v1/analytics/refresh` | Refresh inventory analytics |
| GET | `/api/v1/analytics/risks` | Retrieve SKU-level risk register |
| POST | `/api/v1/actions/propose` | Create replenishment proposal |
| GET | `/api/v1/actions` | Retrieve action proposals |
| POST | `/api/v1/actions/{id}/decision` | Approve or reject a proposal |
| POST | `/api/v1/knowledge/ingest` | Index business knowledge |
| POST | `/api/v1/knowledge/ask` | Ask a business knowledge question |

**API authentication:** Write endpoints require the `X-API-Key` header.

Interactive API documentation:

`http://localhost:8000/docs`

---

## ◈ GETTING STARTED

### Prerequisites

- Python 3.11 or later.
- Git.
- PowerShell on Windows or a terminal on macOS/Linux.
- Optional: OpenAI-compatible API credentials for LLM answer composition.

### 1. Clone the repository

```bash
git clone https://github.com/akankshad1712/aura-intelligence.git
cd aura-intelligence
```

### 2. Create a virtual environment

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

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Open `.env` and configure the following values:

```env
AURA_API_KEY=replace-with-a-strong-random-secret
DATABASE_URL=sqlite:///./aura.db
MODEL_DIR=./artifacts
KNOWLEDGE_DIR=./knowledge
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
LOG_LEVEL=INFO
```

Change the default API key before running the application. Never commit `.env` or expose credentials in screenshots or public repositories.

### 5. Generate demonstration data

```bash
python scripts/generate_demo_data.py
```

The generated CSV is saved to:

```text
data/demo_sales_inventory.csv
```

### 6. Start the FastAPI backend

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the Streamlit dashboard

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run dashboard/Home.py
```

Dashboard:

```text
http://localhost:8501
```

### 8. Run the analytics workflow

Use the dashboard or authenticated API endpoints to:

1. Ingest the demonstration CSV.
2. Train the demand forecasting model.
3. Refresh inventory analytics.
4. Review SKU-level inventory risk.
5. Generate a replenishment proposal.
6. Approve or reject the proposal.
7. Upload a business document and ask a RAG question.

---

## ◈ EXPECTED DATA FORMAT

AURA expects a CSV containing sales and inventory observations.

### Required columns

| Column | Data type | Description |
|---|---|---|
| `date` | Date | Sales observation date |
| `sku` | String | Unique product identifier |
| `units_sold` | Numeric | Units sold |
| `inventory_on_hand` | Numeric | Available inventory |
| `unit_price` | Numeric | Product selling price |
| `supplier_lead_days` | Numeric | Supplier delivery lead time |

### Optional columns

| Column | Description |
|---|---|
| `promotion` | Promotion indicator (0/1) |
| `category` | Product category |
| `supplier` | Supplier identifier |

**Data handling:** AURA validates incoming records, reports rejected rows, and aggregates duplicate SKU/date observations.

---

## ◈ PROJECT STRUCTURE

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
│   └── demo_sales_inventory.csv
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── INTERVIEW_GUIDE.md
│   └── RESUME_BULLETS.md
│
├── knowledge/
├── scripts/
│   └── generate_demo_data.py
│
├── tests/
│   ├── test_api.py
│   ├── test_features.py
│   └── test_rag.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── PROJECT_MANIFEST.json
├── requirements.txt
└── README.md
```

---

## ◈ TESTING & QUALITY

Run the automated test suite from the project root:

```bash
pytest -q
```

The repository includes tests covering:

- API behaviour.
- Feature engineering.
- RAG functionality.

A GitHub Actions CI workflow is included to support automated project checks.

---

## ◈ SECURITY & RESPONSIBLE AI

AURA is built with a human-controlled decision-support approach.

| Area | Design consideration |
|---|---|
| API access | API-key protection for write operations |
| Data validation | Validate uploaded CSV records |
| Document security | Treat uploaded knowledge as untrusted input |
| AI grounding | Use retrieved context for RAG answers |
| Business actions | Require human approval |
| Secrets | Keep API credentials outside version control |
| Auditability | Record proposal decisions and reviewer context |

**Production considerations**

This is a portfolio implementation, not a certified production deployment. A real enterprise deployment would require additional controls such as:

- Managed secrets and identity-based authentication.
- TLS and network security.
- PostgreSQL with database migrations.
- Role-based access control.
- Monitoring, tracing, and alerting.
- Model drift monitoring and scheduled evaluation.
- Backup and recovery procedures.
- Load, security, and integration testing.

---

## ◈ ENGINEERING ROADMAP

Potential next engineering milestones:

| Priority | Enhancement | Benefit |
|---|---|---|
| 01 | PostgreSQL + Alembic | Production-oriented persistence |
| 02 | MLflow | Experiment and model tracking |
| 03 | Rolling-origin backtesting | Stronger forecast evaluation |
| 04 | Drift monitoring | Detect changing demand patterns |
| 05 | Vector database / pgvector | Scalable knowledge retrieval |
| 06 | Role-based access control | More robust approval security |
| 07 | Cloud deployment | Accessible hosted demonstration |
| 08 | Observability | Monitoring and operational visibility |

These are planned improvements, not claims about existing functionality.

---

## ◈ PORTFOLIO & CAREER VALUE

AURA demonstrates an end-to-end combination of software engineering, applied machine learning, and business problem-solving.

### Technical competencies demonstrated

- Python application development.
- REST API design using FastAPI.
- Data ingestion and validation.
- Feature engineering and time-series forecasting.
- Unsupervised anomaly detection.
- Inventory analytics and risk scoring.
- Retrieval-Augmented Generation.
- SQL database integration.
- Interactive dashboard development.
- Human-in-the-loop workflow design.
- Testing, Git, and CI fundamentals.

### Resume-ready project description

**AURA Intelligence — AI-Powered Demand Forecasting & Inventory Risk Platform**

Developed an end-to-end retail intelligence application using Python, FastAPI, Streamlit, and Scikit-learn. Implemented Random Forest demand forecasting, Isolation Forest anomaly detection, SKU-level inventory risk scoring, and TF-IDF-based RAG for document-grounded business questions. Designed a human-reviewed replenishment workflow with approval and rejection tracking, integrating analytics through REST APIs and an interactive dashboard.

---

## ◈ PROJECT DOCUMENTATION

Explore the additional engineering documents:

| Resource | Purpose |
|---|---|
| [Architecture Notes](docs/ARCHITECTURE.md) | Design decisions and system boundaries |
| [Interview Guide](docs/INTERVIEW_GUIDE.md) | Technical discussion and project explanation |
| [Resume Bullets](docs/RESUME_BULLETS.md) | Project achievements and resume wording |
| [API Documentation](http://localhost:8000/docs) | Interactive local API reference |

---

<div align="center">

## ◈ BUILT TO TURN DATA INTO DECISIONS.

**AURA Intelligence**

*Forecast the demand. Detect the risk. Ground the knowledge. Keep humans in control.*

<br/>

[![GitHub Repository](https://img.shields.io/badge/VIEW%20SOURCE-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/akankshad1712/aura-intelligence)

**Developed as an AI / ML and Business Intelligence portfolio project.**

</div>
