# System Design Notes: URL Shortener (ScaleDojo Level 3)

## Overview
Design a horizontally scalable URL shortening service (like TinyURL or bit.ly) that generates unique 7-character short links and redirects users to the original long URL.

### Requirements & Scale
- **Functional:**
  - Shorten long URLs to 7-character short keys
  - Redirect `shortURL → longURL`
- **Traffic & Storage:**
  - **Writes:** 100M URLs/day (~1,160 QPS avg | **3.48K QPS peak**)
  - **Reads:** 1B reads/day (~11,600 QPS avg | **34.8K QPS peak**)
  - **Read-to-Write Ratio:** 10:1
  - **Storage:** ~18.25 TB/year (at 500 bytes/URL)
- **Non-Functional & Constraints:**
  - **Latency:** <120ms
  - **Scalability:** Horizontally scalable
  - **Budget:** $11.45/hr limit (≈ $8,361/month)

---

## Architecture & Component Sizing

| Component | Type / Spec | Role | Est. Cost |
| :--- | :--- | :--- | :--- |
| **Client** | User Device | Sends shorten and redirect requests | — |
| **Load Balancer** | ALB - Standard (default) | Distributes incoming traffic to the web tier | ~$0.023/hr |
| **Shortening Service** | Compute (`t3.medium` ×69) | App/Web server handling URL shortening and redirects | ~$2.87/hr |
| **URL Cache** | Redis Cluster (3 shards) | Caches hot URL mappings for low-latency reads | ~$0.45/hr |
| **URL Store** | Aurora `db.r5.2xlarge` ×6 (70%) | Persistent storage for URL mappings | ~$6.35/hr |
| **Message Queue** | MSK `kafka.m5.large` (3 brokers ×2, 60%) | Decouples async workloads and write traffic | ~$1.26/hr |
| **Monitoring & Alerting** | Grafana Cloud Pro (default) | Observability and alerting for the web server | ~$0.026/hr |

**Total Estimated Cost:** `~$10.98 / $11.45 per hr` (`≈ $8,019 / $8,361 per month`)

---

## Key Design Decisions & Trade-offs
- **Caching Strategy (Cache-Aside vs. Write-Through):** Using a Redis Cluster (3 shards) balances fast redirect latency (<120ms) against data freshness for read-heavy (10:1) workloads.
- **Database Scaling & Sharding:**
  - Scaled vertically to `Aurora db.r5.2xlarge` and horizontally across 6 instances to avoid peak overload.
  - **Shard Key Strategy:** Shard/partition on the **short URL key** (or its hash) so redirect lookups route directly to a single shard without scatter-gather queries.
- **Observability:** Connected `Shortening Service → Monitoring & Alerting` (Grafana Cloud Pro) to track latency, errors, and scaling behavior.

---

## Checklist & Next Steps (8/9 Complete)
- [x] Add a Client
- [x] Clients reach a Load Balancer
- [x] Every Load Balancer reaches a Web Server
- [x] Nothing is overloaded at peak (34.8K reads/s, 3.48K writes/s)
- [x] Bonus: Add Monitoring for observability
- [x] Bonus: Connect Web Server → Monitoring
- [ ] **Remaining:** Confirm the URL Store shard key fits the read pattern (checked when clicking **RUN**)