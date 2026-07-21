Postgres Migration Lab
A hands‑on ETL and data‑migration environment built to demonstrate real‑world patterns for moving data between isolated Postgres databases. This lab showcases schema design, transformation logic, and repeatable migration workflows using Python, SQLAlchemy, psycopg2, and Docker.

📌 Overview
This project simulates a typical enterprise data‑migration scenario:

Source database → legacy structure

Target database → cleaned, standardized schema

Python migration scripts → extract, transform, load

Dockerized environment → reproducible, isolated, and easy to run

pgAdmin → visual inspection and validation

It is designed for learning, team review, and demonstrating ETL engineering fundamentals.

🧱 Architecture
Containers
postgres_src — source database

postgres_tgt — target database

pgadmin — browser‑based DB admin tool

Python Stack
SQLAlchemy — ORM + session management

psycopg2 — direct SQL execution

Config‑driven connections — environment‑based DB URLs

Modular scripts — separate extract, transform, and load logic

📂 Project Structure
Code
postgres-migration-lab/
│
├── dashboard/              # (Optional future FastAPI dashboard)
│
├── db/
│   ├── init_src.sql        # Source schema + seed data
│   ├── init_tgt.sql        # Target schema
│   └── db_config.py        # Connection utilities
│
├── migrations/
│   └── migrate_customers.py # Main ETL script
│
├── docker-compose.yml
├── requirements.txt
└── README.md
🚀 Running the Environment
1. Start Docker
bash
docker-compose up -d
2. Access pgAdmin
URL: http://localhost:5050

Login: (credentials in docker-compose.yml)

Validate both databases and schemas.

3. Run Migration
bash
python migrations/migrate_customers.py
4. Verify Results
Check customers_tgt in pgAdmin to confirm:

transformed names

standardized fields

clean inserts

🔄 ETL Flow
Extract
Pull rows from customers_src using SQLAlchemy sessions.

Transform
Apply business rules such as:

building full_name

normalizing phone numbers

cleaning nulls

mapping fields to new schema

Load
Insert transformed rows into customers_tgt using psycopg2 for speed and control.

📈 Future Enhancements
Add orders migration

Add FastAPI dashboard for visualization

Add SQL Server container for cross‑database migration demos

Add unit tests for transformation logic

Add CI/CD workflow for automated linting and testing

🎯 Purpose
This lab demonstrates:

ETL fundamentals

Cross‑database migration patterns

Clean Python engineering practices

Docker‑based reproducible environments

Realistic schema evolution workflows

It is ideal for interviews, team demos, and expanding into more advanced data‑engineering scenarios.

📞 Contact
Joe Bodden  
Poway, CA
Phone: 619‑438‑3236
GitHub: https://github.com/joeitguy
