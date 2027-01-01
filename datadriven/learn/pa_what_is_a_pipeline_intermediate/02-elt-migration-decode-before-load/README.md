# Elt migration decode before load

> DataDriven lesson · Pipeline Anatomy: Intermediate · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_intermediate)

## Task

A retailer is moving from an on-prem appliance to a cloud warehouse, so point-of-sale rows and a nightly mainframe inventory export land raw in the warehouse and in-warehouse SQL rebuilds curated tables each night for the analyst dashboards. The export arrives as EBCDIC fixed-width records the warehouse cannot parse, so decode it before it loads. Draw the pipeline.

## My design
Here are concise study notes summarizing the accepted pipeline architecture solution on your screen:


### Sources & Ingestion Flow

* **Mainframe Inventory Export (`source`):** Arrives in **EBCDIC** fixed-width format, which the cloud warehouse cannot parse directly.
* **Pre-load Transform (ETL):** Routed through a *Decoding IBM format nightly* transform box (`SCHEDULE: daily`) **before** landing in raw storage.


* **Point of Sale (`Point_of_sale`):** Lands **directly** into raw storage without needing an EBCDIC decode step.

### Storage & Transformation Layers

* **Bronze (Raw Layer):** Stores both the decoded mainframe records and the point-of-sale rows (`LOAD STRATEGY: append`).
* **In-Warehouse SQL Transform (ELT):** A *transform for Data cleaning* step reads from Bronze to rebuild curated tables.
* **Tags:** `DATA QUALITY: uniqueness` and `SCHEDULE: daily` (satisfies the requirement for a defined nightly rebuild trigger).


* **Silver (Curated Layer):** Holds the cleaned, deduplicated tables ready for downstream reporting.
* **Consumer:** **Analyst Dashboard** reads from the Silver layer.

### Key Takeaway

* **Why hybrid?** The EBCDIC decode runs *before* loading (ETL) because the warehouse cannot read the format. The business/cleaning logic runs *after* loading (ELT) inside the warehouse so raw rows remain available for future SQL rebuilds.