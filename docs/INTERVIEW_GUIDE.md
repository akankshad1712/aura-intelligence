# AURA technical interview guide

Be prepared to explain:

1. Why chronological holdout is preferable to random train/test splitting for time series.
2. What lag and rolling-window features mean, and how leakage can occur.
3. Why a seasonal-naive baseline is needed before trusting a complex model.
4. IsolationForest contamination and why anomaly flags require human review.
5. How the inventory risk score is constructed and its limitations.
6. How TF-IDF retrieval differs from embedding-based semantic retrieval.
7. How RAG source attribution works and why the model must be allowed to say "I don't know".
8. Why the LLM cannot directly execute purchasing actions.
9. How API-key auth differs from enterprise OAuth2/OIDC and RBAC.
10. How you would add MLflow, drift monitoring, Azure deployment, PostgreSQL migrations and OpenTelemetry.

Do not memorize claims. Run the project, inspect the code, measure it on a permitted dataset and be ready to discuss trade-offs.
