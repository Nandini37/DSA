# Place six transforms etl or elt

> DataDriven lesson · Pipeline Anatomy: Intermediate · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_intermediate)

## Task

Design a pipeline loading a stream of millions of app events an hour and a product catalog with images into a warehouse, placing 6 transforms as ETL or ELT: type casts, deduplication, email hashing, image feature extraction, sessionizing and a product dimension join. Raw emails in events must never reach the warehouse, its SQL cannot read images, and sessions must be queryable within 15 minutes. Rule changes to the other 3 must rerun as warehouse SQL without a new extract.

## My design

- **queue**: queue
- **source**: Kafka app events
- **source**: product catalog
- **transform**: orchestration
- **storage**: bronze
- **storage**: silver
- **storage**: gold
- **transform**: transform_2 (data quality: uniqueness)
- **transform**: email hashing (freshness: within 15 min)
- **transform**: image_feature_extraction

![diagram](diagram.png)

## Takeaways

- Key idea:
- Mistake to avoid:
