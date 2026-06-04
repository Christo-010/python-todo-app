from flask import Flask, request, redirect

app = Flask("app")

tasks = []

@app.route('/')
def home():
    html = """
    <h2>Todo App</h2>

    <form action="/add" method="post">
        <input type="text" name="task" placeholder="Enter task">
        <input type="submit" value="Add">
    </form>

    <ul>
    """

    for i, task in enumerate(tasks):
        html += f"<li>{task} <a href='/delete/{i}'>Delete</a></li>"

    html += "</ul>"

    return html

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect('/')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)