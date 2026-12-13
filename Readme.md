# Bachat & Expense Tracker

A personal expense and savings (`bachat`) tracker built with **Python (FastAPI + SQLite)** on the backend and **HTML, CSS, and vanilla JavaScript** on the frontend.

## Problem Statement
Tracking daily expenses (`expense`) alongside savings (`bachat`) in scattered notes makes it difficult to see actual spending vs. savings and net balance. This app provides a simple interface and API to log entries, filter by category, check totals, and delete entries.

## Features
- Add new `expense` or `saving` entries with title, category, and positive amount.
- View live summary cards for **Total Expense**, **Total Bachat**, and **Net Balance**.
- Filter entries by category (`All`, `Food`, `Travel`, `Bills`, `Savings`, `General`).
- Delete entries and persist data in SQLite (`bachat_tracker.db`).
- Validate inputs and handle API/UI errors cleanly.

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, Pydantic, SQLite
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch`)
- **Tools:** VS Code, Git, GitHub, CodeZero VS Code Extension (`frigga.code0`)

## Setup and Run Instructions

### 1. Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app:app --reload --port 8000