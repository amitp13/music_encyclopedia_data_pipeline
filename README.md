# Music & Listening Analytics Warehouse

This project is an end-to-end data engineering platform that combines music catalog data from **MusicBrainz** with listening history from **ListenBrainz**. It ingests both datasets on a schedule, loads them incrementally, and models them into analytics-ready tables in a single warehouse.

> **Status:** In progress. The AWS infrastructure (S3 storage and Terraform remote state) is in place. Ingestion, modeling and orchestration are being built next.

## Introduction

Music metadata and listening behavior come in two different shapes. The catalog is relational: artists, recordings, releases, works and labels. Listening history is a log of events: who played which track, and when. Joining the two lets each listen carry full catalog details, so the data can support analysis such as listener retention, catalog coverage and listening trends over time.

Both datasets are open data from the [MetaBrainz Foundation](https://metabrainz.org):

1. **[MusicBrainz](https://musicbrainz.org/):** the music catalog, with a unique MusicBrainz Identifier (MBID) for each artist, recording and release. Ingested from the [MusicBrainz PostgreSQL dumps](https://metabrainz.org/datasets/postgres-dumps), which are published twice a week.
2. **[ListenBrainz](https://listenbrainz.org/):** listening history submitted by all ListenBrainz users. Ingested from the [ListenBrainz data dumps](https://listenbrainz.readthedocs.io/en/latest/users/listenbrainz-dumps.html): a full export published around the 1st and 15th of each month, plus daily incremental dumps.

## Core Objectives

1. **Unified data foundation:** ingest the MusicBrainz catalog and the ListenBrainz listening history into one storage layer.
2. **Scheduled orchestration:** automate the download, validation, incremental loading and transformation of the daily ListenBrainz dumps, with a separate, less frequent refresh of the MusicBrainz catalog.
3. **Dimensional modeling:** transform raw data into clean staging tables and analytics-ready dimensional models using SQL.
4. **Entity resolution and data quality:** link listens to MusicBrainz entities by MBID where an MBID is available, report how many listens remain unmapped, and enforce data quality checks, deduplication and freshness checks.
5. **Analytics layer:** serve curated tables ready for dashboards and ad hoc analysis.

## Infrastructure

The AWS infrastructure is defined in code with Terraform, in region `us-east-2`.

1. **Raw data bucket (`amit-music-raw`):** the landing zone for downloaded dump files. Versioning is enabled, and public access is blocked.
2. **Remote state:** Terraform state is stored in a separate S3 bucket (`amit-music-tfstate`) with versioning, encryption and S3-native state locking (`use_lockfile`).

## Repository Structure

```
infra/
  bootstrap/   One-time setup: creates the Terraform state bucket (uses local state)
  main/        Main infrastructure: the raw data bucket (state stored in S3)
requirements.txt
```

`bootstrap/` is applied once to create the state bucket. `main/` stores its state in that bucket and holds all other infrastructure.