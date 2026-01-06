# Asana Data Simulator

## Overview
This tool generates a realistic seed dataset for a Reinforcement Learning (RL) environment simulating the Asana project management platform.

It creates a synthetic B2B SaaS organization with realistic teams, users, projects, and task workflows, saving the result to a SQLite database.

## Features
- **Realistic Data:** Uses real-world naming conventions for companies, users, and tasks.
- **Relational Integrity:** Ensures strict consistency (e.g., tasks are only assigned to team members).
- **Temporal Consistency:** Ensures logical dates (Tasks are created after Projects, which are created after Teams).
- **Scalable:** Capable of generating thousands of entities.

## Project Structure
```text
├── src/
│   ├── generators/       # Modules for creating Users, Projects, Tasks
│   ├── models/           # Data classes
│   ├── scrapers/         # Data loading logic
│   ├── utils/            # Helper functions and constants
│   └── main.py           # Entry point
├── output/               # Where the database file is saved
├── schema.sql            # Database schema definition
└── requirements.txt      # Python dependencies
