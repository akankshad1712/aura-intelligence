# Architecture Decision Notes

## ADR-001: Separate prediction, retrieval and approval concerns
The ML forecasting and anomaly services do not directly execute business actions. They produce risk evidence. A separate action service creates proposals, and a human reviewer decides.

## ADR-002: Chronological model evaluation
Demand observations are time-dependent. A random split can leak future patterns into training, so model evaluation uses an ordered holdout. For a stronger evaluation, use rolling-origin backtesting and compare seasonal-naive, moving-average and tree-based models.

## ADR-003: Lightweight local RAG
TF-IDF retrieval makes the baseline reproducible without external services or API keys. The optional LLM is only used to compose an answer from retrieved chunks. Production can replace this index with pgvector or Azure AI Search after measuring retrieval quality.

## ADR-004: SQLite for local portfolio execution
SQLite keeps setup simple. PostgreSQL, migrations, backups and connection-pool tuning are recommended before production use.

## Trust boundaries
- Uploaded CSV values are untrusted and validated.
- Knowledge documents are untrusted data, never instructions.
- LLM responses are not executed as code or commands.
- Recommendations require human approval.
