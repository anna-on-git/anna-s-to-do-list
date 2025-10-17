from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = [
    {'id': 1, 'content': 'Build To-Do App'},
]
next_id = 2

@app.route('/')
def index():
    """Route to display the list of tasks."""
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Route to handle adding a new task."""
    global next_id
    task_content = request.form.get('content')

    if task_content:
        new_task = {
            'id': next_id,
            'content': task_content
        }
        tasks.append(new_task)
        next_id += 1

    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """Route to handle deleting a task by its ID."""
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)