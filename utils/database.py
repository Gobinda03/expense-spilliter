import sqlite3

DB_NAME = 'expenses.db'

# Connection
def get_connection():
    return sqlite3.connect(DB_NAME)

# Create Tables
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Group table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS groups(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   group_name TEXT
                   )
    """)
    # Member table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS members(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   group_id INTEGER,
                   member_name TEXT
                   )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   group_id INTEGER,
                   title TEXT,
                   amount REAL,
                   paid_by TEXT,
                   category TEXT,
                   expense_date TEXT
                   )
    """)

    conn.commit()
    conn.close()


# Group Function
def create_group(group_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO groups(group_name) VALUES (?)",
        (group_name,)
    )

    group_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return group_id

def get_groups():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM groups")

    data = cursor.fetchall()
    conn.close()

    return data


# Member Functions
def add_member(group_id, member_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO members(group_id, member_name) VALUES (?, ?)",
        (group_id, member_name)
    )

    conn.commit()
    conn.close()

def get_members(group_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT member_name FROM members WHERE group_id = ?
        """,
        (group_id,)
    )

    data = cursor.fetchall()
    conn.close()

    return [member[0] for member in data]



def add_expense(
        group_id,
        title, 
        amount, 
        paid_by, 
        category, 
        expense_date
    ):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO expenses(group_id, title, amount, paid_by, category, expense_date)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (group_id, title, amount, paid_by, category, expense_date)
    )

    conn.commit()
    conn.close()

def get_all_expenses(group_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
                   SELECT * FROM expenses WHERE group_id = ?
                   """, 
                   (group_id,)
                   )
    data = cursor.fetchall()

    conn.close()
    return data

def get_group_summary(group_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount, paid_by
        FROM expenses
        WHERE group_id = ?
    """, (group_id,))

    data = cursor.fetchall()
    conn.close()

    return data

def delete_group(group_id):

    conn = get_connection()
    cursor = conn.cursor()

    # delete members
    cursor.execute("""
        DELETE FROM members
        WHERE group_id = ?
    """, (group_id,))

    # delete expenses
    cursor.execute("""
        DELETE FROM expenses
        WHERE group_id = ?
    """, (group_id,))

    # delete group
    cursor.execute("""
        DELETE FROM groups
        WHERE id = ?
    """, (group_id,))

    conn.commit()
    conn.close()

def get_group_details(group_id):

    conn = get_connection()
    cursor = conn.cursor()

    # group name
    cursor.execute("""
        SELECT group_name
        FROM groups
        WHERE id = ?
    """, (group_id,))
    group_name = cursor.fetchone()[0]

    # members
    cursor.execute("""
        SELECT member_name
        FROM members
        WHERE group_id = ?
    """, (group_id,))
    members = [m[0] for m in cursor.fetchall()]

    # expenses count + total
    cursor.execute("""
        SELECT COUNT(*), COALESCE(SUM(amount), 0)
        FROM expenses
        WHERE group_id = ?
    """, (group_id,))
    count, total = cursor.fetchone()

    conn.close()

    return {
        "group_name": group_name,
        "members": members,
        "total_expenses": total,
        "transactions": count
    }