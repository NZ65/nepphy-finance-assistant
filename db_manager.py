import sqlite3

DB_PATH = 'nepphy.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Tabel User
    cursor.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY, name TEXT)')
    # Tabel Transaksi
    cursor.execute('''CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        user_id INTEGER, 
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
        type TEXT, 
        amount REAL, 
        description TEXT)''')
    conn.commit()
    conn.close()

def save_transaction(t_type, amount, description):
    """Fungsi ini akan dipanggil oleh Gemini AI"""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("INSERT INTO transactions (user_id, type, amount, description) VALUES (1, ?, ?, ?)", 
                    (t_type, amount, description))
        conn.commit()
        conn.close()
        return f"Berhasil mencatat {description} sebesar Rp{amount:,.0f}."
    except Exception as e:
        return f"Gagal menyimpan: {str(e)}"

if __name__ == "__main__":
    init_db()
    print("✅ Database Nepphy Siap!")
