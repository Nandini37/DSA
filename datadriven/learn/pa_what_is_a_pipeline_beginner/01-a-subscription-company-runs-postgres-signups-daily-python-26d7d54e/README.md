# A subscription company runs postgres signups daily python 26d7d54e

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

A subscription company's Postgres signups table keeps only 90 days of rows, but its Looker dashboard must show signups by country for every day since launch. Draw a batch load that runs once a night, reads the signups from Postgres and writes them to the Snowflake daily_signups_by_country table, adding only that run's day of counts. Connect the Looker dashboard so it reads from that table.

## My design

- **source**: Postgres signups (90-day retention) (schedule: daily, delivery: at least once)
- **transform**: Daily Python ETL (load strategy: merge (upsert))
- **storage**: Snowflake daily_signups_by_country (load strategy: merge (upsert), layout: serves scans)
- **consumer**: Looker dashboard (schedule: daily)

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
