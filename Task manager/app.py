print("SERVER STARTED SUCCESSFULLY")
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return "Task Management Application"


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')


# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            return "Login Successful!"
        else:
            return "Invalid Username or Password"

    return render_template('login.html')


# ---------------- DASHBOARD (FORCE TEST FIRST) ----------------
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']

        cursor.execute(
            "INSERT INTO tasks(title, description) VALUES(?, ?)",
            (title, description)
        )

        conn.commit()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()

    return render_template('dashboard.html', tasks=tasks)

@app.route('/delete/<int:id>')
def delete_task(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/dashboard')
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_task(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']

        cursor.execute(
            "UPDATE tasks SET title=?, description=? WHERE id=?",
            (title, description, id)
        )

        conn.commit()
        conn.close()

        return redirect('/dashboard')

    cursor.execute("SELECT * FROM tasks WHERE id=?", (id,))
    task = cursor.fetchone()

    conn.close()

    return render_template('update.html', task=task)

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)