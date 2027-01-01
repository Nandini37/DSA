# A startup has nine fragile point to point pipelines on the c 256aaeae

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

A startup's Product, Finance and Support dashboards each pull straight from its Postgres checkout database, Stripe and Zendesk, which makes 9 fragile point-to-point pipelines. Replace them with a nightly batch pipeline: read every source into a single nightly batch job, run that job on a scheduler so it starts on its own each night, and load its output into one shared warehouse. Point all 3 dashboards at the warehouse instead of the sources. When a night's run is retried, it must load only the day it owns, so a rerun replaces that day rather than adding it twice.

## My design

- **source**: 3 sources (Postgres, Stripe, Zendesk)
- **transform**: 9 per-team ETLs (one per source x dashboard)
- **consumer**: 3 dashboards (Product, Finance, Support)
- **storage**: storage (layout: partitioned by date, load strategy: insert overwrite)
- **transform**: schedule nightly batch job (schedule: daily)

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
