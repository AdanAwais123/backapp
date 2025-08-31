from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('Data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    name TEXT NOT NULL
                )''')
    conn.commit()
    conn.close()

init_db()    

@app.route("/", methods=["GET", "POST"])
def index():
    conn = sqlite3.connect('Data.db')
    c = conn.cursor()

    # If form is submitted
    if request.method == "POST":
        name = request.form.get("username")
        if name:
            c.execute("INSERT INTO users(name) VALUES(?)", (name,))
            conn.commit()
            conn.close()
            return redirect("/")  # Refresh page after inserting

    # Get all users
    c.execute("SELECT * FROM users")
    users = c.fetchall()
    conn.close()
    return render_template("index.html", users=users)
    
@app.route("/delete/<int:user_id>")
def delete_user(user_id):
    conn = sqlite3.connect('Data.db')
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
