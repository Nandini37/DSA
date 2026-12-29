# Level 2 — The 3-Tier Web App - System Design | ScaleDojo

> ScaleDojo · Easy · missions 8/8 · captured 2026-12-29 · [open level](https://scaledojo.dev/playground/level_2)

## Problem

**Design the 3-Tier Web App.**

The holy grail of backend design. Users connect to a Load Balancer, which distributes their requests evenly across multiple Web Servers, which finally read/write data to a SQL Database. Read first Vertical vs Horizontal Scaling Load Balancers: L4 vs L7 Presentation, Logic, and Data Tiers

## Requirements

| | |
|---|---|
| **Functional** | Build a 3-tier web app for a simple SaaS blog. |
| **Non-Functional** | Must handle traffic spikes without dropping requests; Uptime >99.0%. |
| **Constraints** | Every logic node must connect to the data layer. |
| **Budget** | $0.421/hr limit. ≈ $307 / month |
| **Capacity** | ~10K DAU, ~100 req/sec peak, ~5GB database, ~1KB avg response. |
| **Key Trade-Off** | Horizontal scaling (add servers) vs vertical scaling (bigger server). |
| **Connection Direction** | Arrows follow the request, not the data, just like a real system design interview. Interviewers only expect the request path (e.g. Client → CDN, not CDN → Client). The response is implicit, so most pairs need just one arrow. A few pairs are true exceptions, like a MessageQueue and its Worker, because both arrows are separate operations rather than a reply, one enqueues a job, the other is the worker pulling it independently. Show less |

## My design

_No components found on the canvas._

### Request flow

```mermaid
flowchart TD
  WebServer["Web Server"]
  SQLDatabase["SQL Database"]
  Cache["Cache"]
  Client["Client"]
  LoadBalancer["Load Balancer"]
  MonitoringAlerting["Monitoring & Alerting"]
  WebServer --> SQLDatabase
  WebServer --> Cache
  Client --> LoadBalancer
  LoadBalancer --> WebServer
  SQLDatabase --> MonitoringAlerting
  WebServer --> MonitoringAlerting
```

## My takeaways

- Why this design works:
- Trade-off I chose:
- What I would change at larger scale: add more server, and database replica
