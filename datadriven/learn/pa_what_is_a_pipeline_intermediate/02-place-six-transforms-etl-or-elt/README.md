Here are concise study notes for the solved **ETL vs ELT** architecture task:

### Task Requirements

* **Sources:** A stream of millions of app events/hour (`Kafka app events`) and a `product catalog` with images.
* **6 Transforms to Place:** Type casts, deduplication, email hashing, image feature extraction, sessionizing, and a product dimension join.
* **Key Constraints:**
* Raw emails must never reach the warehouse.
* Warehouse SQL cannot read images.
* Sessions must be queryable within 15 minutes.
* Rule changes to the remaining transforms must rerun as warehouse SQL without a new extract.



### Architecture & Transform Placement

* **ETL (Before Loading into `bronze`):**
* **Email hashing:** Placed after the `queue` and before `bronze` so raw emails never land in storage.
* **Image feature extraction:** Placed before `bronze` (reading from `product catalog`) because warehouse SQL cannot process image files directly.


* **ELT (Inside the Warehouse, `bronze` → `silver` → `gold`):**
* **Type casts, deduplication (`uniqueness`), sessionizing, and product dimension join:** Run as warehouse SQL (`transform_2`) reading from raw `bronze` data into `silver` and `gold`. Keeping the raw rows allows you to rerun transforms whenever business rules change without re-extracting.


* **Orchestration & Freshness:**
* Use the `orchestration` node to trigger both `image_feature_extraction` and the in-warehouse `transform_2` step.
* Tag **sessionizing (`transform_2`)** explicitly with a **15-minute freshness or schedule**—putting the 15-minute tag only on ingestion (`email hashing`) isn't enough to guarantee queryable sessions within the window.



### Key Takeaway

Choose **ETL vs ELT per transform**, not for the whole pipeline:

* Use **ETL** when raw data must never be stored (PII/emails) or cannot be read by SQL (images).
* Use **ELT** for everything else so you preserve raw history and can recompute downstream logic in SQL.