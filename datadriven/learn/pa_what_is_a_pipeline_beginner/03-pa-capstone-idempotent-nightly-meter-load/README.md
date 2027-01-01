# Pa capstone idempotent nightly meter load

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

Design a nightly batch pipeline for a utility that loads each day's meter readings from a PostgreSQL billing database, landing them raw, cleaning them, and building a daily usage table read by a billing dashboard. An orchestrator must run the stages in dependency order and retry a stage that fails. Because a retry reruns a stage, every load must be idempotent: rerunning a day replaces that day instead of appending it twice. If the extract returns zero rows, the run must stop before it overwrites good data.

## My design

- **source**: postgress billing database
- **storage**: storage (load strategy: insert overwrite)
- **consumer**: consumer
- **quality_gate**: QUALITY (error handling: fail the run, alerting: on failure, data quality: •)
- **transform**: Data Cleaning (parallelism: 3 partitions, freshness: within 24 h, schedule: daily)
- **quality_gate**: QUALITY
- **storage**: raw_readings (load strategy: insert overwrite, layout: partitioned by date)
- **storage**: cleaned_readings (layout: partitioned by date, load strategy: insert overwrite)
- **transform**: build_daily_usage
- **transform**: orchestrator (schedule: cron, error handling: retry 3x with backoff)

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
