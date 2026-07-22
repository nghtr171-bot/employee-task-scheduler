from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models.task import Task

task_bp = Blueprint('task', __name__)

@task_bp.route('/')
def index():
    tasks = Task.query.all()
    return render_template('task/index.html', tasks=tasks)

@task_bp.route('/add', methods=['POST'])
def add():
    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')

    new_task = Task(title=title, description=description, priority=priority)
    db.session.add(new_task)
    db.session.commit()
    flash('Thêm công việc thành công!', 'success')
    return redirect(url_for('task.index'))

@task_bp.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    flash('Đã xóa công việc!', 'success')
    return redirect(url_for('task.index'))