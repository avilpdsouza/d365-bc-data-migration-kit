# D365 BC Data Migration Kit

Goal: A ready-to-use starter for migrating master & transactional data into **Microsoft Dynamics 365 Business Central**.  
Includes ETL scripts, mapping templates, sample datasets, and CI checks.

## Features
- CSV → API loader with retries & logging
- Data mapping templates (fields, datatypes)
- Sample data dictionary
- GitHub Actions CI (Python)
- Security: .env for credentials, no secrets committed

## Getting Started (local)
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python .\src\loader.py

## Structure
- src/ → ETL loader scripts
- etl/ → utilities for extract/transform/load
- mapping/ → CSV → D365 field templates
- sample-data/ → mock datasets
- docs/ → architecture & migration notes
- adr/ → Architecture Decision Records

## Roadmap
- [ ] Add Vendors master migration
- [ ] Add Customers master migration
- [ ] Add Open Transactions migration

## License
MIT
