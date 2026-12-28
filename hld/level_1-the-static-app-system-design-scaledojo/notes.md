# Level 1 — The Static App - System Design | ScaleDojo

> ScaleDojo · Easy · missions 4/7 · captured 2026-12-28 · [open level](https://scaledojo.dev/playground/level_1)

## Problem

**Design the Static App.**

Design the simplest possible architecture: a static website served to users across the globe. Traffic originates from a Client, hits a Content Delivery Network (CDN) for fast loading, and falls back to Blob Storage where the actual files live.

## Requirements

| | |
|---|---|
| **Functional** | Serve a static HTML portfolio globally. |
| **Non-Functional** | Initial load must be fast (<150ms) for any region. |
| **Constraints** | Use high-availability storage. |
| **Budget** | $0.0877/hr limit. ≈ $64 / month |
| **Capacity** | Tiny scale: ~1K daily visitors, ~50 static files, ~500MB total storage. |
| **Key Trade-Off** | CDN caching vs origin-direct: latency vs cache-invalidation complexity. |
| **Bonus** | Add observability for production readiness. |
| **Connection Direction** | Arrows follow the request, not the data, just like a real system design interview. |

## My design

_No components found on the canvas._

### Request flow

```mermaid
flowchart TD
  Client["Client"]
  EdgeCache["Edge Cache"]
  AssetStorage["Asset Storage"]
  Client --> EdgeCache
  EdgeCache --> AssetStorage
```

## My takeaways

- Why this design works:
- Trade-off I chose:
- What I would change at larger scale:
