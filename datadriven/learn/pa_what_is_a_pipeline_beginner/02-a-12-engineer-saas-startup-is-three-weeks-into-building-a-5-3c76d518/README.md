# A 12 engineer saas startup is three weeks into building a 5 3c76d518

> DataDriven lesson · Pipeline Anatomy: Beginner · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_beginner)

## Task

Replace the 6-node pipeline on the canvas with the smallest design that serves 2 needs from a read replica of the production Postgres database. An analyst needs last quarter's signup total once, for the CEO, and the ops lead must be sent the previous day's signup count every morning. Give each need the cheaper tool that meets it, a direct query or a scheduled batch job on the replica, and draw its path from the replica to the person who needs the result.

## My design

- **source**: Postgres app DB (production) (schedule: daily)
- **storage**: Snowflake quarterly_signups
- **consumer**: Looker - 'CEO question' dashboard
- **storage**: postgress read replica
- **transform**: daily signup
- **consumer**: ops lead morning count
- **consumer**: Ad hoc sql query by person

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
