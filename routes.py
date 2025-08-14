from flask import render_template, request, redirect, url_for
from models import db, Task
from datetime import datetime

def init_routes(app):

    @app.route('/')
    def index():
        tasks = Task.query.order_by(Task.due_date).all()
        return render_template('index.html', tasks=tasks)

    @app.route('/add', methods=['GET', 'POST'])
    def add_task():
        if request.method == 'POST':
            title = request.form['title']
            due_date = datetime.strptime(request.form['due_date'], "%Y-%m-%d").date()
            task = Task(title=title, due_date=due_date)
            db.session.add(task)
            db.session.commit()
            return redirect(url_for('index'))
        return render_template('add_task.html')

    @app.route('/edit/<int:id>', methods=['GET', 'POST'])
    def edit_task(id):
        task = Task.query.get_or_404(id)
        if request.method == 'POST':
            task.title = request.form['title']
            task.due_date = datetime.strptime(request.form['due_date'], "%Y-%m-%d").date()
            task.is_done = 'is_done' in request.form
            db.session.commit()
            return redirect(url_for('index'))
        return render_template('edit_task.html', task=task)

    @app.route('/delete/<int:id>')
    def delete_task(id):
        task = Task.query.get_or_404(id)
        db.session.delete(task)
        db.session.commit()
        return redirect(url_for('index'))
