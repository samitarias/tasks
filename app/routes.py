from flask import Blueprint, render_template, request, redirect, url_for
from .models import Task
from . import db


main = Blueprint('main', __name__)


@main.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form.get('title')
        if title:
            task = Task(title=title)
            db.session.add(task)
            db.session.commit()
            return redirect(url_for('main.index'))  

    tasks = Task.query.all()
    return render_template('index.html', tasks=tasks)

@main.route('/complete/<int:task_id>')
def complete(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed = True
    db.session.commit()
    return redirect(url_for('main.index'))


@main.route('/delete/<int:task_id>')
def delete(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('main.index'))