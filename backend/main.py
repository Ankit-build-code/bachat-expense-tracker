import sqlite3
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DB_NAME = "bachat_tracker.db"

app = FastAPI(title="Bachat & Expense Tracker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                entry_type TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


init_db()


class EntryInput(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    entry_type: str = Field(...)  # "expense" या "saving"
    category: str = Field(..., min_length=1, max_length=50)
    amount: float = Field(..., gt=0, le=10000000)


@app.get("/api/entries")
def get_entries(category: Optional[str] = None):
    try:
        with get_db() as conn:
            if category and category != "All":
                rows = conn.execute(
                    "SELECT * FROM entries WHERE category = ? ORDER BY id DESC",
                    (category,),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM entries ORDER BY id DESC"
                ).fetchall()

            all_rows = conn.execute("SELECT entry_type, amount FROM entries").fetchall()

        total_expense = sum(
            r["amount"] for r in all_rows if r["entry_type"] == "expense"
        )
        total_saving = sum(
            r["amount"] for r in all_rows if r["entry_type"] == "saving"
        )

        return {
            "entries": [dict(r) for r in rows],
            "summary": {
                "total_expense": round(total_expense, 2),
                "total_saving": round(total_saving, 2),
                "balance": round(total_saving - total_expense, 2),
            },
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading entries: {e}")


@app.post("/api/entries", status_code=201)
def add_entry(data: EntryInput):
    title_clean = data.title.strip()
    type_clean = data.entry_type.strip().lower()
    cat_clean = data.category.strip()

    if not title_clean:
        raise HTTPException(status_code=400, detail="Title cannot be empty")
    if type_clean not in ("expense", "saving"):
        raise HTTPException(status_code=400, detail="Type must be expense or saving")

    try:
        with get_db() as conn:
            cur = conn.execute(
                """
                INSERT INTO entries (title, entry_type, category, amount)
                VALUES (?, ?, ?, ?)
                """,
                (title_clean, type_clean, cat_clean, float(data.amount)),
            )
            conn.commit()
            row = conn.execute(
                "SELECT * FROM entries WHERE id = ?", (cur.lastrowid,)
            ).fetchone()
        return dict(row)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving entry: {e}")


@app.delete("/api/entries/{entry_id}")
def delete_entry(entry_id: int):
    if entry_id <= 0:
        raise HTTPException(status_code=400, detail="Invalid entry ID")
    try:
        with get_db() as conn:
            cur = conn.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
            conn.commit()
            if cur.rowcount == 0:
                raise HTTPException(status_code=404, detail="Entry not found")
        return {"message": "Entry deleted"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting entry: {e}")