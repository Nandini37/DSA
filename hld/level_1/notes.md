# ScaleDojo — level_1

_Captured: 2026-12-28_

**Page:** Level 1: The Static App

## Review / feedback

```text
Level 1: The Static App
Back to Lab
LVL 1
The Static App
Watch Video Explanation
Report
Level Map
Murphy's Lab
1062
1
COMPONENTS
6
SHOW ALL COMPONENTS (42)
RECOMMENDED
3
Client
(User)
NEEDED
Edge Cache
(Content Delivery Network)
NEEDED
$1
/M requests
Asset Storage
(S3)
NEEDED
$0.4
/M requests
COMPUTE
1
Web Server
(App Server)
$0.0416
/hr each
STORAGE
1
SQL Database
(PostgreSQL)
$0.068
/hr each
SERVICES
1
Monitoring & Alerting
$0.026
/hr flat
📝
DRAG TO ADD NOTES

Double-click label to rename. Hover node for notes.

Design canvas. Tab moves between the components and connections. Press Enter or Space to select one, the arrow keys to move it, and Delete to remove it. Press C on a component to draw an arrow from it to another component. To add a component, Tab to the components list and press Enter on one.

The design now has 4 components and 4 connections.
Client
USER
User Device
✎
Edge Cache
NETWORKING
CloudFront Standard (default)
~$0.0592
/ HR
✎
Asset Storage
COMPUTE
S3 Standard (default)
~$0.00237
/ HR
✎
Monitoring & Alerting
SERVICES
Grafana Cloud Pro (default)
~$0.026
/ HR
✎
~$0.0876 / $0.0877
/hr est.
≈ $64 / $64 /mo
RUN
LVL 1
Easy
The Static App
Interview mode
Progress
7/7
THE CHALLENGE
Design the Static App.

Design the simplest possible architecture: a static website served to users across the globe. Traffic originates from a Client, hits a Content Delivery Network (CDN) for fast loading, and falls back to Blob Storage where the actual files live.

DESIGN SPECIFICATIONS
FUNCTIONAL

Serve a static HTML portfolio globally.

NON-FUNCTIONAL

Initial load must be fast (<150ms) for any region.

CONSTRAINTS

Use high-availability storage.

BUDGET

$0.0877/hr limit.

≈ $64 / month

CAPACITY

Tiny scale: ~1K daily visitors, ~50 static files, ~500MB total storage.

KEY TRADE-OFF

CDN caching vs origin-direct: latency vs cache-invalidation complexity.

BONUS

Add observability for production readiness.

CONNECTION DIRECTION

Arrows follow the request, not the data, just like a real system design interview.

Read more
MISSIONS
7/7
ARCHITECTURE HINTS

Ask AI Architect

Free to open - 2 credits per message
```
