# Pick full or incremental load per table

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

A clinic chain's dashboard query is too heavy to rerun on the PostgreSQL replica each time it opens, and managers only need yesterday's numbers. Replace it with scheduled nightly batch loads from the replica into a warehouse the dashboard reads, done by 7am. Rewrite the 300-row clinics table in full each night, since its rows are edited and deleted in place. Appointments is too large to reread and changes for 3 days after a visit, so overwrite only its last 3 days.

## My design

- **source**: postgress replica
- **transform**: transform (schedule: cron)
- **storage**: clinics table (load strategy: full refresh)
- **storage**: appointment table (layout: partitioned by date, load strategy: insert overwrite)
- **transform**: transform appoinment (schedule: cron)
- **consumer**: manager dashboard

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
