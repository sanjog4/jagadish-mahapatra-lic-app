"""
Database module for LIC Policy Management CRM
Handles SQLite database initialization and all database operations
"""

import sqlite3
import os
from datetime import datetime, date, timedelta
from dateutil.relativedelta import relativedelta

# Database file path
DB_FILE = "lic_crm.db"

def get_db_connection():
    """Get database connection with row factory for column access"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Initialize database with required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Create Clients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            client_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT,
            date_of_birth TEXT,
            address TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Create Policies table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS policies (
            policy_number TEXT PRIMARY KEY,
            client_id INTEGER NOT NULL,
            plan_name TEXT NOT NULL,
            sum_assured REAL NOT NULL,
            premium_amount REAL NOT NULL,
            premium_frequency TEXT NOT NULL,
            doc TEXT NOT NULL,
            maturity_date TEXT NOT NULL,
            last_premium_paid_date TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (client_id) REFERENCES clients(client_id)
        )
    ''')

    conn.commit()
    conn.close()
    print("Database initialized successfully!")

def calculate_next_premium_due(doc_str, frequency, last_paid_str=None):
    """
    Calculate the next premium due date based on DOC and frequency
    Also considers the last premium paid date
    """
    if not doc_str:
        return None

    doc = datetime.strptime(doc_str, "%Y-%m-%d").date()

    # If there's a last paid date, calculate next due from that
    if last_paid_str:
        last_paid = datetime.strptime(last_paid_str, "%Y-%m-%d").date()
        base_date = last_paid
    else:
        base_date = doc

    # Calculate next due based on frequency
    frequency_map = {
        "Monthly": 1,
        "Quarterly": 3,
        "Half-Yearly": 6,
        "Yearly": 12
    }

    months_to_add = frequency_map.get(frequency, 1)
    next_due = base_date + relativedelta(months=months_to_add)

    return next_due

def calculate_policy_status(next_due_date):
    """
    Calculate policy status based on next premium due date
    Returns: Active, Grace Period, Lapsed, or Matured
    """
    if not next_due_date:
        return "Unknown"

    today = date.today()

    # Check if policy is matured
    # This is handled separately, but we'll check here too
    if next_due_date > today + timedelta(days=365):
        # This logic needs maturity date, so return based on days
        pass

    days_until_due = (next_due_date - today).days

    if days_until_due >= 0:
        return "Active"
    elif -30 <= days_until_due < 0:
        return "Grace Period"
    else:
        return "Lapsed"

def get_policy_status(policy_row):
    """
    Get complete policy status including matured check
    """
    # First check if matured
    if policy_row['maturity_date']:
        maturity_date = datetime.strptime(policy_row['maturity_date'], "%Y-%m-%d").date()
        if date.today() >= maturity_date:
            return "Matured"

    # Calculate next premium due date
    if policy_row['last_premium_paid_date']:
        next_due = calculate_next_premium_due(
            policy_row['doc'],
            policy_row['premium_frequency'],
            policy_row['last_premium_paid_date']
        )
    else:
        next_due = calculate_next_premium_due(
            policy_row['doc'],
            policy_row['premium_frequency']
        )

    if not next_due:
        return "Unknown"

    return calculate_policy_status(next_due)

def get_all_clients():
    """Get all clients from database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients ORDER BY name")
    clients = cursor.fetchall()
    conn.close()
    return clients

def get_client_by_id(client_id):
    """Get a single client by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clients WHERE client_id = ?", (client_id,))
    client = cursor.fetchone()
    conn.close()
    return client

def add_client(name, phone=None, email=None, date_of_birth=None, address=None):
    """Add a new client to the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO clients (name, phone, email, date_of_birth, address)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, phone, email, date_of_birth, address))
    conn.commit()
    client_id = cursor.lastrowid
    conn.close()
    return client_id

def update_client(client_id, name, phone=None, email=None, date_of_birth=None, address=None):
    """Update an existing client"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE clients
        SET name = ?, phone = ?, email = ?, date_of_birth = ?, address = ?
        WHERE client_id = ?
    ''', (name, phone, email, date_of_birth, address, client_id))
    conn.commit()
    conn.close()

def delete_client(client_id):
    """Delete a client and all associated policies"""
    conn = get_db_connection()
    cursor = conn.cursor()
    # First delete associated policies
    cursor.execute("DELETE FROM policies WHERE client_id = ?", (client_id,))
    # Then delete the client
    cursor.execute("DELETE FROM clients WHERE client_id = ?", (client_id,))
    conn.commit()
    conn.close()

def get_all_policies():
    """Get all policies with client names"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.*, c.name as client_name
        FROM policies p
        LEFT JOIN clients c ON p.client_id = c.client_id
        ORDER BY p.maturity_date
    ''')
    policies = cursor.fetchall()
    conn.close()
    return policies

def get_policies_with_status():
    """Get all policies with calculated status"""
    policies = get_all_policies()
    result = []
    for p in policies:
        policy_dict = dict(p)
        policy_dict['status'] = get_policy_status(p)
        # Calculate next premium due
        if p['last_premium_paid_date']:
            policy_dict['next_premium_due'] = calculate_next_premium_due(
                p['doc'], p['premium_frequency'], p['last_premium_paid_date']
            )
        else:
            policy_dict['next_premium_due'] = calculate_next_premium_due(
                p['doc'], p['premium_frequency']
            )
        result.append(policy_dict)
    return result

def get_policy_by_number(policy_number):
    """Get a single policy by policy number"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.*, c.name as client_name
        FROM policies p
        LEFT JOIN clients c ON p.client_id = c.client_id
        WHERE p.policy_number = ?
    ''', (policy_number,))
    policy = cursor.fetchone()
    conn.close()
    return policy

def add_policy(policy_number, client_id, plan_name, sum_assured,
               premium_amount, premium_frequency, doc, maturity_date,
               last_premium_paid_date=None):
    """Add a new policy to the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO policies (
            policy_number, client_id, plan_name, sum_assured,
            premium_amount, premium_frequency, doc, maturity_date,
            last_premium_paid_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (policy_number, client_id, plan_name, sum_assured,
          premium_amount, premium_frequency, doc, maturity_date,
          last_premium_paid_date))
    conn.commit()
    conn.close()

def update_policy(policy_number, plan_name, sum_assured,
                 premium_amount, premium_frequency, doc, maturity_date,
                 last_premium_paid_date=None):
    """Update an existing policy"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE policies
        SET plan_name = ?, sum_assured = ?, premium_amount = ?,
            premium_frequency = ?, doc = ?, maturity_date = ?,
            last_premium_paid_date = ?
        WHERE policy_number = ?
    ''', (plan_name, sum_assured, premium_amount, premium_frequency,
          doc, maturity_date, last_premium_paid_date, policy_number))
    conn.commit()
    conn.close()

def delete_policy(policy_number):
    """Delete a policy"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM policies WHERE policy_number = ?", (policy_number,))
    conn.commit()
    conn.close()

def record_premium_payment(policy_number, payment_date):
    """Record a premium payment and update last paid date"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE policies
        SET last_premium_paid_date = ?
        WHERE policy_number = ?
    ''', (payment_date, policy_number))
    conn.commit()
    conn.close()

def search_clients(search_term):
    """Search clients by name"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM clients
        WHERE name LIKE ?
        ORDER BY name
    ''', (f'%{search_term}%',))
    clients = cursor.fetchall()
    conn.close()
    return clients

def search_policies(search_term):
    """Search policies by policy number or client name"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.*, c.name as client_name
        FROM policies p
        LEFT JOIN clients c ON p.client_id = c.client_id
        WHERE p.policy_number LIKE ? OR c.name LIKE ?
        ORDER BY p.policy_number
    ''', (f'%{search_term}%', f'%{search_term}%'))
    policies = cursor.fetchall()
    conn.close()
    return policies

def get_dashboard_stats():
    """Get dashboard statistics"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Total clients
    cursor.execute("SELECT COUNT(*) as count FROM clients")
    total_clients = cursor.fetchone()['count']

    # Total policies
    cursor.execute("SELECT COUNT(*) as count FROM policies")
    total_policies = cursor.fetchone()['count']

    # Total sum assured
    cursor.execute("SELECT SUM(sum_assured) as total FROM policies")
    total_sum = cursor.fetchone()['total'] or 0

    # Active policies count
    policies = get_policies_with_status()
    active_count = sum(1 for p in policies if p['status'] == 'Active')

    conn.close()

    return {
        'total_clients': total_clients,
        'total_policies': total_policies,
        'total_sum_assured': total_sum,
        'active_policies': active_count
    }

def get_upcoming_premiums(days=30):
    """Get policies with premiums due in next X days"""
    policies = get_policies_with_status()
    upcoming = []
    today = date.today()

    for p in policies:
        if p['status'] == 'Matured':
            continue

        if p['next_premium_due']:
            days_until = (p['next_premium_due'] - today).days
            if 0 <= days_until <= days:
                upcoming.append({
                    'client_name': p['client_name'],
                    'policy_number': p['policy_number'],
                    'next_due_date': p['next_premium_due'],
                    'premium_amount': p['premium_amount'],
                    'days_until': days_until
                })

    # Sort by days until due
    upcoming.sort(key=lambda x: x['days_until'])
    return upcoming

def get_lapsed_policies():
    """Get all lapsed policies"""
    policies = get_policies_with_status()
    lapsed = []
    today = date.today()

    for p in policies:
        if p['status'] == 'Lapsed':
            if p['next_premium_due']:
                days_overdue = (today - p['next_premium_due']).days
                lapsed.append({
                    'client_name': p['client_name'],
                    'policy_number': p['policy_number'],
                    'next_due_date': p['next_premium_due'],
                    'premium_amount': p['premium_amount'],
                    'days_overdue': days_overdue
                })

    # Sort by days overdue (most overdue first)
    lapsed.sort(key=lambda x: x['days_overdue'], reverse=True)
    return lapsed

def get_upcoming_maturities(days=60):
    """Get policies maturing in next X days"""
    policies = get_policies_with_status()
    upcoming = []
    today = date.today()

    for p in policies:
        if p['status'] == 'Matured':
            continue

        if p['maturity_date']:
            maturity_date = datetime.strptime(p['maturity_date'], "%Y-%m-%d").date()
            days_until = (maturity_date - today).days
            if 0 <= days_until <= days:
                upcoming.append({
                    'client_name': p['client_name'],
                    'policy_number': p['policy_number'],
                    'maturity_date': maturity_date,
                    'sum_assured': p['sum_assured'],
                    'days_until': days_until
                })

    # Sort by days until maturity
    upcoming.sort(key=lambda x: x['days_until'])
    return upcoming

def get_policies_by_status(status):
    """Get all policies with a specific status"""
    policies = get_policies_with_status()
    return [p for p in policies if p['status'] == status]

# Initialize database on module import
if not os.path.exists(DB_FILE):
    init_database()