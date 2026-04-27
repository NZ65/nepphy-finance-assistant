import os
import sqlite3
import sys
from flask import Flask, render_template, session, redirect, url_for, request
from dotenv import load_dotenv

sys.path.append('..')
load_dotenv(dotenv_path='../.env')

app = Flask(__name__)
app.secret_key = os.getenv("WEB_SECRET_KEY")

@app.route('/')
def index():
    if not session.get('logged_in'): return redirect(url_for('login'))
    conn = sqlite3.connect('../nepphy.db')
    conn.row_factory = sqlite3.Row
    trans = conn.execute("SELECT * FROM transactions ORDER BY date DESC LIMIT 15").fetchall()
    conn.close()
    return render_template('chat.html', transactions=trans)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST' and request.form['pw'] == os.getenv("ADMIN_PASSWORD"):
        session['logged_in'] = True
        return redirect(url_for('index'))
    return '<h3>Nepphy Login</h3><form method="post"><input name="pw" type="password"><button>Login</button></form>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
