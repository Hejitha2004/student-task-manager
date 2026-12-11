from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)

from app import models

main = Blueprint("main", __name__)


@main.route("/")
def index():
    tasks = models.get_all_tasks()

    total = len(tasks)
    completed = sum(t["status"] == "Completed" for t in tasks)
    pending = sum(t["status"] == "Pending" for t in tasks)
    in_progress = sum(t["status"] == "In Progress" for t in tasks)

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending,
        in_progress=in_progress
    )


@main.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    due_date = request.form.get("due_date", "")
    priority = request.form.get("priority", "Medium")

    if not title:
        flash("Task title is required.", "error")
        return redirect(url_for("main.index"))

    if priority not in ["Low", "Medium", "High"]:
        flash("Invalid priority.", "error")
        return redirect(url_for("main.index"))

    models.create_task(title, description, due_date, priority)

    flash("Task added successfully!", "success")
    return redirect(url_for("main.index"))


@main.route("/update/<int:task_id>", methods=["POST"])
def update_task(task_id):
    task = models.get_task(task_id)

    if task is None:
        flash("Task not found.", "error")
        return redirect(url_for("main.index"))

    status = request.form.get("status", "Pending")

    if status not in ["Pending", "In Progress", "Completed"]:
        flash("Invalid task status.", "error")
        return redirect(url_for("main.index"))

    models.update_task(
        task_id,
        task["title"],
        task["description"],
        task["due_date"],
        task["priority"],
        status
    )

    flash("Task status updated!", "success")
    return redirect(url_for("main.index"))


@main.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    task = models.get_task(task_id)

    if task is None:
        flash("Task not found.", "error")
    else:
        models.delete_task(task_id)
        flash("Task deleted successfully!", "success")

    return redirect(url_for("main.index"))
