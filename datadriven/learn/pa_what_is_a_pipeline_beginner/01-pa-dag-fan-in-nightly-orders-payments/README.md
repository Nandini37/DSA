# Pa dag fan in nightly orders payments

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

Design a nightly batch pipeline in which an orchestrator runs the tasks that extract the day's orders from MySQL and the day's payments from an API. Both extracts feed a row-count check, and the warehouse loads only after it passes. Each run overwrites only its own date's partition, so a rerun replaces that day instead of duplicating it. Finance reads the warehouse on a dashboard each morning, so it must be refreshed within 24 hours.

## My design

- **source**: Order MySQL (schedule: daily, delivery: at least once)
- **source**: Payment API (schedule: daily, delivery: at least once)
- **quality_gate**: QUALITY (data quality: •, error handling: fail the run, alerting: on failure)
- **transform**: Build gold DBT (load strategy: insert overwrite)
- **consumer**: Finance Dashboard (freshness: within 24 h)
- **transform**: transform order (schedule: daily)
- **transform**: transform payment api (schedule: daily)
- **storage**: storage_2 (freshness: within 24 h)
- **transform**: orchestrator DAG (freshness: within 24 h)

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
