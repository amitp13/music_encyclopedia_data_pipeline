# Music & Listening Analytics Warehouse 

This project is an end-to-end data engineering and analytics platform that unifies canonical music metadata from **MusicBrainz** with high-volume playback event streams from **ListenBrainz**. Designed for continuous ingestion, dimensional modeling, and incremental transformation, this repository provides a production-style foundation for developing scalable data pipelines and downstream music analytics.

## Introduction

Music metadata and user listening behavior live in two distinct worlds: rich, relational catalog entities (artists, recordings, releases, works, and labels) and high-velocity, append-only event logs (user listens, timestamps, and unmapped playback strings). By resolving raw listening events against structured catalog attributes, the platform enables repeatable data modeling, entity resolution, and downstream analytics—such as listener retention, catalog coverage, artist discovery funnels, and temporal listening trends. This project bridges both open datasets from the [MetaBrainz Foundation](https://metabrainz.org) inside a unified analytical warehouse:

* **[MusicBrainz](https://musicbrainz.org/):** Provides canonical MusicBrainz Identifiers (MBIDs), structured entity hierarchies, and community-curated catalog attributes via [MusicBrainz PostgreSQL & JSON Dumps](https://metabrainz.org/datasets/postgres-dumps).
* **[ListenBrainz](https://listenbrainz.org/):** Provides historical playback histories and real-time scrobble events via [MetaBrainz Datasets](https://metabrainz.org/datasets) and the [ListenBrainz API](https://listenbrainz.readthedocs.io/en/latest/users/api/index.html).


## Core Objectives

* **Unified Data Foundation:** Ingest and normalize static/slowly changing catalog dumps from MusicBrainz alongside high-volume event streams from ListenBrainz.
* **Continuous Orchestration:** Automate extraction, schema validation, incremental loading, and transformation runs on a scheduled and event-driven cadence.
* **Analytics Engineering & Modeling:** Transform raw, semi-structured data into clean staging, intermediate, and analytics-ready dimensional models (star schemas and One Big Table marts) using modular SQL.
* **Entity Resolution & Data Quality:** Map raw MessyBrainz IDs (MSIDs) to canonical MBIDs while enforcing automated data quality tests, deduplication, and freshness checks.
* **Extensible Analytics Layer:** Serve curated datasets ready for BI dashboards, ad-hoc exploration, recommendation prototypes, and statistical modeling.

