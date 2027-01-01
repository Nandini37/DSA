# Hotel pipeline blast radius cadence retry page

> DataDriven lesson · Pipeline Anatomy: Intermediate · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_intermediate)

## Task

A hotel booking pipeline lands a bookings change stream every 15 minutes, clickstream files hourly and partner rates daily, all in the same raw store. An hourly Airflow DAG merges them, retrying 3 times, and feeds a finance export plus a quality gate releasing to a revenue dashboard and a pricing model. Draw it, marking each source's cadence and the merge's failure behaviour, and put the on-call page on the one stage whose failure stalls all 3 readers.

## My design

- **zone**: `SOURCE`
  - **source**: `booking`
  - **source**: `clickstream`
  - **source**: `partner_rates`
- **transform**: `orchestration_15mins` (schedule: `every 15 min`, delivery: `at least once`, error handling: `retry 3x with backoff`, `send to dead-letter queue`)
- **transform**: `orchestration_hourly` (schedule: `hourly`, delivery: `at least once`, error handling: `retry 3x with backoff`, `send to dead-letter queue`)
- **transform**: `orchestration_daily` (schedule: `daily`, delivery: `at least once`, error handling: `retry 3x with backoff`, `send to dead-letter queue`)
- **zone**: `ELT`
  - **storage**: `bronze`
  - **transform**: `Airflow hourly merge` (schedule: `hourly`, load strategy: `merge (upsert)`, error handling: `retry 3x with backoff`, alerting: `page on-call`, `on failure`)
  - **storage**: `curated`
- **quality_gate**: `quality_gate` (data quality: `completeness`, `validity`)
- **storage**: `pricing_model`
- **consumer**: `finance report`
- **consumer**: `revenue_dashboard`

![diagram](diagram.png)

### Flow Summary

```mermaid
flowchart LR
    subgraph SOURCE
        S1
        S2
        S3
    end

    S1 --> T1[Transform: orchestration_15mins<br/>Schedule: every 15 min<br/>Retry 3x + DLQ]
    S2 --> T2[Transform: orchestration_hourly<br/>Schedule: hourly<br/>Retry 3x + DLQ]
    S3 --> T3[Transform: orchestration_daily<br/>Schedule: daily<br/>Retry 3x + DLQ]

    subgraph ELT
        T1 --> B[Storage: bronze]
        T2 --> B
        T3 --> B
        B --> M[Transform: Airflow hourly merge<br/>Schedule: hourly<br/>Merge upsert<br/>Retry 3x + Page on-call on failure]
        M --> C[Storage: curated]
    end

    C --> Q[Quality: quality_gate<br/>Completeness + Validity]
    Q --> R1[Storage: pricing_model]
    Q --> R2[Consumer: finance report]
    Q --> R3[Consumer: revenue_dashboard]

```
Takeaways
Key idea: Concentrate alerting (like page on-call on failure) and retry policies (retry 3x with backoff) on the single choke-point stage (Airflow hourly merge) whose failure stalls all downstream readers (pricing_model, finance report, and revenue_dashboard). Mark every source's ingestion cadence explicitly (every 15 min, hourly, daily) and wire the quality_gate (completeness, validity) to release data to every downstream consumer.

Mistake to avoid: Giving the merge step only a schedule without failure/alerting tags (retry 3x, page on-call), or leaving any downstream reader (such as revenue_dashboard) disconnected from the quality_gate.
