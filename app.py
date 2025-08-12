from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect('contacts.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT,
            email TEXT NOT NULL,
            phone TEXT,
            address TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('contacts.db')
    c = conn.cursor()
    c.execute("SELECT * FROM contacts")
    contacts = c.fetchall()
    conn.close()
    return render_template('index.html', contacts=contacts)

@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        phone = request.form['phone']
        address = request.form['address']

        conn = sqlite3.connect('contacts.db')
        c = conn.cursor()
        c.execute("INSERT INTO contacts (first_name, last_name, email, phone, address) VALUES (?, ?, ?, ?, ?)",
                  (first_name, last_name, email, phone, address))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add_edit.html', action="Add", contact=None)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_contact(id):
    conn = sqlite3.connect('contacts.db')
    c = conn.cursor()
    c.execute("SELECT * FROM contacts WHERE id=?", (id,))
    contact = c.fetchone()
    conn.close()

    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        phone = request.form['phone']
        address = request.form['address']

        conn = sqlite3.connect('contacts.db')
        c = conn.cursor()
        c.execute("UPDATE contacts SET first_name=?, last_name=?, email=?, phone=?, address=? WHERE id=?",
                  (first_name, last_name, email, phone, address, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add_edit.html', action="Edit", contact=contact)

@app.route('/view/<int:id>')
def view_contact(id):
    conn = sqlite3.connect('contacts.db')
    c = conn.cursor()
    c.execute("SELECT * FROM contacts WHERE id=?", (id,))
    contact = c.fetchone()
    conn.close()
    return render_template('view.html', contact=contact)

@app.route('/delete/<int:id>')
def delete_contact(id):
    conn = sqlite3.connect('contacts.db')
    c = conn.cursor()
    c.execute("DELETE FROM contacts WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
