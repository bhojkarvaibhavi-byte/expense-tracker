from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Initialize the database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT,
                    type TEXT,
                    amount REAL,
                    category TEXT,
                    description TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

# Main route
@app.route('/')
def index():
    return render_template('index.html')

# Route to add a transaction
@app.route('/add', methods=['POST'])
def add_transaction():
    data = request.json
    date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    trans_type = data['type']
    amount = data['amount']
    category = data['category']
    description = data['description']

    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('INSERT INTO transactions (date, type, amount, category, description) VALUES (?, ?, ?, ?, ?)',
              (date, trans_type, amount, category, description))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

# Route to get all transactions
@app.route('/transactions', methods=['GET'])
def get_transactions():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM transactions ORDER BY date DESC')
    transactions = c.fetchall()
    conn.close()
    return jsonify(transactions)

# Route to delete a transaction by ID
@app.route('/delete/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('DELETE FROM transactions WHERE id = ?', (transaction_id,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'deleted'})

# Route to get summary of income, expense, and balance
@app.route('/summary')
def summary():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT type, amount FROM transactions')
    rows = c.fetchall()
    conn.close()

    income = sum(row[1] for row in rows if row[0] == 'income')
    expense = sum(row[1] for row in rows if row[0] == 'expense')
    balance = income - expense

    return jsonify({'income': income, 'expense': expense, 'balance': balance})

# Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)
