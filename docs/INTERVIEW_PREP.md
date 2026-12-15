# Interview Preparation — `synthetic-training-data-generator`

- **Category:** Data Annotation and Dataset Engineering
- **Target Role:** Dataset Engineer
- **Architecture:** SHA-256 deduplication, PII regex filtering, and synthetic provenance.
- **Key Design Decision:** Tagging every generated record with annotation_source=synthetic_generated.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`1/1` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `synthetic-training-data-generator` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
