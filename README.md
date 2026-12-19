# fde-practice

## Project
An API for tracking samples through a sequencing lab.
A sampleg (ID, patient, type such as blood, tumor or bone marrow, collection date, concentration) moves through statuses: received, then sequenced or failed. As of right now there is the Sample data model, which validates incoming data (ID format, no future collection dates, positive concentration). It's built up across sessions, ending as a deployed service on AWS.

## Setup

```bash
uv sync
```

## Commands

```bash
uv run pytest                  # run tests
uv run ruff check .            # lint
uv run ruff format .           # format
uv run pyright src/
```