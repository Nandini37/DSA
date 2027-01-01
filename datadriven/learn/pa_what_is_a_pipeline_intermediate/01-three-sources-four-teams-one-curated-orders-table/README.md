# Three sources four teams one curated orders table

> DataDriven lesson · Pipeline Anatomy: Intermediate · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_intermediate)

## Task

A food-delivery marketplace has 3 sources (PostgreSQL orders, MySQL menus, a promotions API) and 4 teams that each clean their own copy, so order counts disagree and a test-order filter fix reached only 2 teams. Redesign it in bronze, silver and gold layers: land every source raw in object storage, have one job build a curated orders table on the lake that drops test orders, and give each team its own warehouse serving table read from the curated one.

## My design

- **source**: PostgresSQL orders
- **source**: MySQL
- **source**: promotions API
- **storage**: bronze
- **storage**: silver
- **transform**: transform
- **storage**: raw
- **storage**: Team 1 warehouse serving table
- **storage**: team2 wrehouse serving tabl

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
