from flask import Blueprint,render_template,redirect,request,url_for,flash,session
from app import db
from app.models import Task

tasks_bp=Blueprint('task',__name__)

@tasks_bp.route('/')
def view_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    tasks=Task.query.filter_by(
        user_id=session['user_id']
    ).all()

    return render_template('tasks.html',tasks=tasks)


@tasks_bp.route('/add',methods=["POST"])
def add_tasks():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    title=request.form.get('title')
    if title:
        new_task=Task(title=title,status='pending' ,user_id=session["user_id"]) #here if there is new title in task html so means we added an task so we need to stored it in database so we will store it in Task table title as new title and make status pending as default
        db.session.add(new_task)
        db.session.commit()
        flash('task addes successfully','success')
    return redirect(url_for('task.view_tasks'))

@tasks_bp.route('/toggle/<int:task_id>',methods=["POST"])
def toggle_status(task_id):
    task=Task.query.get(task_id)
    if task:
        if task.status=='pending':
            task.status='working'
        elif task.status=='working':
            task.status='done'
        else:
            task.status="pending"
        db.session.commit()
    return redirect(url_for('task.view_tasks'))


@tasks_bp.route('/clear',methods=['POST'])
def clear_tasks():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    Task.query.filter_by(user_id=session['user_id']).delete()
    db.session.commit()
    flash('all tasks cleared!','info')
    return redirect(url_for('task.view_tasks'))


@tasks_bp.route('/delete/<int:task_id>',methods=["POST"])
def delete_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    task=Task.query.get(task_id)

    if task and task.user_id==session['user_id']:
        db.session.delete(task)
        db.session.commit()
        flash('task deleted','success')
    return redirect(url_for('task.view_tasks'))