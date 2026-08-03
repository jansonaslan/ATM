import mysql.connector

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "atm",
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def account_exists(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM accounts WHERE name = %s", (name,))
    exists = cur.fetchone()[0] > 0
    cur.close()
    conn.close()
    return exists


def create_account(name, pin):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO accounts (name, pin) VALUES (%s, %s)", (name, pin))
    conn.commit()
    cur.close()
    conn.close()


def get_account(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, pin, balance FROM accounts WHERE name = %s", (name,)
    )
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row:
        return {"id": row[0], "name": row[1], "pin": row[2], "balance": float(row[3])}
    return None


def update_balance(name, new_balance):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE accounts SET balance = %s WHERE name = %s", (new_balance, name)
    )
    conn.commit()
    cur.close()
    conn.close()


def add_transaction(name, ttype, amount, balance_after):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO transactions (account_id, type, amount, balance_after) "
        "SELECT id, %s, %s, %s FROM accounts WHERE name = %s",
        (ttype, amount, balance_after, name),
    )
    conn.commit()
    cur.close()
    conn.close()


def get_transactions(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT type, amount, balance_after FROM transactions "
        "WHERE account_id = (SELECT id FROM accounts WHERE name = %s) "
        "ORDER BY created_at DESC",
        (name,),
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"type": r[0], "amount": r[1], "balance_after": r[2]} for r in rows]