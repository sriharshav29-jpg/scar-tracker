import sqlite3
from contextlib import contextmanager
from datetime import date

DB_PATH = "scar_tracker.db"

STATUSES = ["Open", "Response received", "Under review", "Closed"]

EDITABLE_FIELDS = {
    "status",
    "due_date",
    "problem",
    "containment",
    "root_cause",
    "corrective_action",
    "verification",
    "prevention",
    "closure_notes",
}


@contextmanager
def connect():
    """Open the database, save changes, and always close it."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us read columns by name
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db():
    """Create the table if it does not exist yet."""
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS scars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                scar_number TEXT NOT NULL UNIQUE,
                supplier TEXT NOT NULL,
                part_number TEXT DEFAULT '',
                problem TEXT NOT NULL,
                date_opened TEXT NOT NULL,
                due_date TEXT,
                status TEXT NOT NULL DEFAULT 'Open',
                containment TEXT DEFAULT '',
                root_cause TEXT DEFAULT '',
                corrective_action TEXT DEFAULT '',
                verification TEXT DEFAULT '',
                prevention TEXT DEFAULT '',
                closure_notes TEXT DEFAULT ''
            )
            """
        )


def next_scar_number():
    """Suggest the next number, like SCAR-2026-003."""
    year = date.today().year
    with connect() as conn:
        row = conn.execute(
            "SELECT COUNT(*) AS n FROM scars WHERE scar_number LIKE ?",
            (f"SCAR-{year}-%",),
        ).fetchone()
    return f"SCAR-{year}-{row['n'] + 1:03d}"


def add_scar(scar_number, supplier, problem, part_number="", due_date=None, date_opened=None):
    """Add one SCAR and return its id."""
    date_opened = date_opened or date.today().isoformat()
    with connect() as conn:
        cur = conn.execute(
            """
            INSERT INTO scars (scar_number, supplier, part_number, problem, date_opened, due_date)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (scar_number, supplier, part_number, problem, date_opened, due_date),
        )
        return cur.lastrowid


def list_scars(status=None):
    """Return all SCARs (or only one status), soonest due date first."""
    query = "SELECT * FROM scars"
    params = ()
    if status:
        query += " WHERE status = ?"
        params = (status,)
    query += " ORDER BY due_date IS NULL, due_date"
    with connect() as conn:
        return [dict(row) for row in conn.execute(query, params).fetchall()]


def get_scar(scar_id):
    """Return one SCAR as a dictionary, or None."""
    with connect() as conn:
        row = conn.execute("SELECT * FROM scars WHERE id = ?", (scar_id,)).fetchone()
    return dict(row) if row else None


def update_scar(scar_id, **fields):
    """Update only the fields given, such as update_scar(1, status='Closed')."""
    bad = set(fields) - EDITABLE_FIELDS
    if bad:
        raise ValueError(f"Cannot edit: {', '.join(sorted(bad))}")
    if not fields:
        return
    if "status" in fields and fields["status"] not in STATUSES:
        raise ValueError(f"Unknown status: {fields['status']}")
    assignments = ", ".join(f"{name} = ?" for name in fields)
    with connect() as conn:
        conn.execute(
            f"UPDATE scars SET {assignments} WHERE id = ?",
            (*fields.values(), scar_id),
        )