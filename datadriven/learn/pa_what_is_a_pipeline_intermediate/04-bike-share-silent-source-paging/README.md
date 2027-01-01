# Bike share silent source paging

> DataDriven lesson · Pipeline Anatomy: Intermediate · diagram challenge · captured 2027-01-01 · [open lesson](https://datadriven.io/learn/pa_what_is_a_pipeline_intermediate)

## Task

A bike-share company lands Kafka dock events hourly and a membership database change stream every 15 minutes in a raw store, and an orchestrated hourly job builds curated rides once both have landed. A quality check releases each hour to the finance dashboard and the maintenance report. Draw the pipeline so a freshness alert on the raw store pages the ingestion team when a source goes silent, before either reader sees a stale hour.

![diagram](diagram.png)

## Problem Statement

A bike-share platform ingests two sources into a raw store (`bronze_db`) at different cadences:
* **`kafka_dock_events`**: Arrives **hourly**
* **`membership_db`** (change stream): Arrives **every 15 minutes**

An orchestrated hourly job builds `curated.rides` once both sources have landed, and a quality gate releases each hourly batch to two downstream consumers: `finance_dashboard` and `maintence_report`.

**Goal:** Ensure a freshness alert on the raw store pages the ingestion team as soon as a source goes silent, before either downstream reader sees a stale hour.

---

## Architecture Overview

```mermaid
flowchart LR
    subgraph Sources
        K[kafka_dock_events]
        M[membership_db<br/>change stream]
    end

    subgraph Ingestion
        O1[orchestration_hourly<br/>hourly · at least once]
        D1[DAG_15mins<br/>every 15 min · at least once]
    end

    subgraph Raw Layer
        B[(bronze_db<br/>apply CDC · completeness)]
    end

    subgraph Curated Layer
        O2[orchestrated_hourly<br/>hourly · at least once]
        C[(curated.rides<br/>merge / upsert)]
    end

    subgraph Serving & Consumers
        Q{quality_gate}
        F[finance_dashboard]
        R[maintence_report]
    end

    K --> O1 --> B
    M --> D1 --> B
    B --> O2 --> C --> Q
    Q --> F
    Q --> R
Component ConfigurationLayerComponentSchedule / CadenceDelivery / Load StrategyData Quality & FreshnessAlerting ConfigurationIngestionorchestration_hourlyHourlyAt least onceFreshness: within 15 minPage on-call, on failure, on SLA missIngestionDAG_15minsEvery 15 minAt least once—Page on-call, on failure, on SLA missRaw Storebronze_db—Apply CDCCompleteness; Freshness: within 15 minPage on-call, on SLA miss, on failure, on quality failureCuratedorchestrated_hourlyHourlyAt least once——Curatedcurated.rides—Merge (upsert)—On failureQualityquality_gate———Validates hourly buildConsumersfinance_dashboard, maintence_report———Read from quality_gateKey Design DecisionsAlert at the raw store, not just the quality gateA downstream quality gate only evaluates data that actually arrives. If an upstream source goes completely silent, the gate won't fire. Placing freshness and SLA-miss alerting directly on bronze_db pages the ingestion team immediately before the hourly job serves stale data.Operational Check: Per-Source Freshness ClocksBecause kafka_dock_events lands hourly while membership_db lands every 15 minutes, applying a single global 15-minute freshness threshold to bronze_db will trigger false pages for the hourly source. In production, configure freshness thresholds per source on its own independent clock.
