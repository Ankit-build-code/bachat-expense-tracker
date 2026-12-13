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


## CodeZero Tasks & Verification

1. **Task 1: Workspace & CodeZero Setup**
   - **What I did:** Opened the project folder in VS Code and set up Copilot CLI / CodeZero for working on the tracker.
   - **How I verified:** Checked the active folder and confirmed CodeZero/CLI opened cleanly without mixing unrelated files.

2. **Task 2: Backend API & Summary Logic Check**
   - **What I did:** Reviewed the FastAPI endpoints (`GET /api/entries`, `POST /api/entries`, `DELETE /api/entries/{entry_id}`) and expense/saving/balance calculation.
   - **How I verified:** Started `uvicorn` and tested adding, filtering, and deleting entries to confirm totals updated properly.

3. **Task 3: SQLite Storage Persistence Check**
   - **What I did:** Checked SQLite table creation and saving/reading of expense and bachat entries.
   - **How I verified:** Added entries in the app, refreshed the page / restarted the server, and verified the records stayed saved.

4. **Task 4: Frontend UI & Filter Behavior Check**
   - **What I did:** Checked the HTML form, summary cards, category filter, and `fetch()` calls in JavaScript.
   - **How I verified:** Opened `index.html` in the browser, switched categories, and tested entry creation and deletion on screen.

5. **Task 5: Validation & Error Handling Check**
   - **What I did:** Checked handling for empty/invalid inputs and backend connection errors.
   - **How I verified:** Tested invalid inputs or stopped backend responses and confirmed clear error messages appeared without crashing.