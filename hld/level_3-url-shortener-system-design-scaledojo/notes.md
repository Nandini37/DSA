# Level 3 — URL Shortener - System Design | ScaleDojo

> ScaleDojo · Easy · missions 8/9 · captured 2026-12-31 · [open level](https://scaledojo.dev/playground/level_3)

## Problem

**Design an URL Shortener.**

Design a URL shortening service like TinyURL or bit.ly. Users submit a long URL and receive a short 7-character link. When someone clicks the short link, they are redirected to the original URL. The system needs to handle 100M URLs generated per day with a 10:1 read-to-write ratio. Read first Why Caching Works: Locality & Hit Rates Caching Strategies Database Sharding & Partitioning

## Requirements

| | |
|---|---|
| **Functional** | 1. Shorten URLs (short 7-char keys) 2. Redirect shortURL → longURL. |
| **Non-Functional** | Scale to millions of clicks (10:1 read/write ratio) with <120ms latency. |
| **Constraints** | Design must be horizontally scalable. |
| **Budget** | $11.45/hr limit. ≈ $8,361 / month |
| **Capacity** | 100M URLs/day write, 1B reads/day (10:1 ratio). Write QPS ~1, 160. Read QPS ~11, 600. Storage: ~18.25TB/year at 500 bytes/URL. |
| **Key Trade-Off** | Cache-aside vs write-through: read speed vs data freshness. |
| **Connection Direction** | Arrows follow the request, not the data, just like a real system design interview. |

## My design

_No components found on the canvas._

### Request flow

```mermaid
flowchart TD
  Client["Client"]
  LoadBalancer["Load Balancer"]
  MessageQueue["Message Queue"]
  URLCache["URL Cache"]
  MonitoringAlerting["Monitoring & Alerting"]
  ShorteningService["Shortening Service"]
  URLStore["URL Store"]
  Client --> LoadBalancer
  MessageQueue --> URLCache
  MessageQueue --> MonitoringAlerting
  URLCache --> MonitoringAlerting
  ShorteningService --> MessageQueue
  MessageQueue --> URLStore
  ShorteningService --> MonitoringAlerting
  URLStore --> MonitoringAlerting
  ShorteningService --> URLCache
  ShorteningService --> URLStore
  LoadBalancer --> ShorteningService
```

## My takeaways

- Why this design works:
- Trade-off I chose:
- What I would change at larger scale:
