import sqlite3
from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            priority TEXT NOT NULL DEFAULT 'Medium',
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db.commit()


def get_all_tasks():
    db = get_db()
    return db.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()


def get_task(task_id):
    db = get_db()
    return db.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    ).fetchone()


def create_task(title, description, due_date, priority):
    db = get_db()
    db.execute(
        """
        INSERT INTO tasks (title, description, due_date, priority)
        VALUES (?, ?, ?, ?)
        """,
        (title, description, due_date, priority)
    )
    db.commit()


def update_task(task_id, title, description, due_date, priority, status):
    db = get_db()
    db.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, due_date = ?,
            priority = ?, status = ?
        WHERE id = ?
        """,
        (title, description, due_date, priority, status, task_id)
    )
    db.commit()


def delete_task(task_id):
    db = get_db()
    db.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    db.commit()

