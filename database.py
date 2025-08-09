"""
Database module for Glanzwerk Rheinland Invoicing System
Handles SQLite database operations for customers, services, invoices, and invoice items.
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class DatabaseManager:
    def __init__(self, db_path: str = "glanzwerk_invoicing.db"):
        """Initialize database manager with SQLite database."""
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection with row factory."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Initialize database with required tables and default data."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create customers table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                kfz_kennzeichen TEXT UNIQUE NOT NULL,
                tel_number TEXT
            )
        """)
        
        # Create services table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS services (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                standard_price REAL NOT NULL
            )
        """)
        
        # Create invoices table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                invoice_number TEXT NOT NULL UNIQUE,
                invoice_date TEXT NOT NULL,
                due_date TEXT,
                customer_id INTEGER NOT NULL,
                subtotal REAL NOT NULL,
                discount_amount REAL NOT NULL DEFAULT 0.0,
                tax_amount REAL NOT NULL,
                total_amount REAL NOT NULL,
                payment_method TEXT NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customers (id)
            )
        """)
        
        # Create invoice_items table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS invoice_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                invoice_id INTEGER NOT NULL,
                service_name TEXT NOT NULL,
                quantity REAL NOT NULL,
                unit_price REAL NOT NULL,
                line_total REAL NOT NULL,
                FOREIGN KEY (invoice_id) REFERENCES invoices (id)
            )
        """)
        
        # Insert default services if table is empty
        cursor.execute("SELECT COUNT(*) FROM services")
        if cursor.fetchone()[0] == 0:
            default_services = [
                ("Außenreinigung per Hand", 25.0),
                ("Felgenreinigung & Flugrostentfernung", 15.0),
                ("Innenraumreinigung", 30.0),
                ("Lederreinigung & -pflege", 40.0),
                ("Lederreparatur", 60.0),
                ("Polster- & Teppichreinigung", 35.0),
                ("Scheibenreinigung innen & außen", 20.0),
                ("Lackpolitur & Glanzversiegelung", 80.0),
                ("Nano-Keramik-Versiegelung", 150.0),
                ("Motorraumreinigung", 45.0),
                ("Geruchsneutralisierung & Ozonbehandlung", 50.0),
                ("Tierhaarentfernung", 25.0),
                ("Hagelschaden- und Dellenentfernung (Ausbeulen ohne Lackieren)", 100.0),
                ("Auto Folieren", 200.0),
                ("Abhol- und Bringservice", 30.0),
                ("Innen- & Außenreinigung", 70.0),
                ("GlanzWerk Premium", 149.0)
            ]
            
            cursor.executemany(
                "INSERT INTO services (name, standard_price) VALUES (?, ?)",
                default_services
            )
        
        conn.commit()
        conn.close()
    
    def get_or_create_customer(self, name: str, kfz_kennzeichen: str, tel_number: str = None) -> int:
        """Get existing customer or create new one. Returns customer ID."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Try to find existing customer by KFZ-Kennzeichen
        cursor.execute("SELECT id FROM customers WHERE kfz_kennzeichen = ?", (kfz_kennzeichen,))
        result = cursor.fetchone()
        
        if result:
            customer_id = result[0]
            # Update name and tel_number if provided
            cursor.execute(
                "UPDATE customers SET name = ?, tel_number = ? WHERE id = ?",
                (name, tel_number, customer_id)
            )
        else:
            # Create new customer
            cursor.execute(
                "INSERT INTO customers (name, kfz_kennzeichen, tel_number) VALUES (?, ?, ?)",
                (name, kfz_kennzeichen, tel_number)
            )
            customer_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return customer_id
    
    def get_customer_by_kfz(self, kfz_kennzeichen: str) -> Optional[Dict]:
        """Get customer by KFZ-Kennzeichen."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM customers WHERE kfz_kennzeichen = ?", (kfz_kennzeichen,))
        result = cursor.fetchone()
        
        conn.close()
        
        if result:
            return dict(result)
        return None
    
    def get_all_services(self) -> List[Dict]:
        """Get all available services."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM services ORDER BY name")
        results = cursor.fetchall()
        
        conn.close()
        return [dict(row) for row in results]
    
    def get_next_invoice_number(self) -> str:
        """Generate next invoice number starting from 1001."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT MAX(CAST(SUBSTR(invoice_number, 1) AS INTEGER)) FROM invoices WHERE invoice_number GLOB '[0-9]*'")
        result = cursor.fetchone()[0]
        
        conn.close()
        
        if result is None:
            return "1001"
        else:
            return str(result + 1)
    
    def create_invoice(self, customer_id: int, invoice_items: List[Dict], 
                      discount_amount: float = 0.0, payment_method: str = "Bar") -> int:
        """Create new invoice with items. Returns invoice ID."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Calculate totals
        subtotal = sum(item['quantity'] * item['unit_price'] for item in invoice_items)
        subtotal_after_discount = subtotal - discount_amount
        tax_amount = subtotal_after_discount * 0.19  # 19% MwSt
        total_amount = subtotal_after_discount + tax_amount
        
        # Get next invoice number
        invoice_number = self.get_next_invoice_number()
        invoice_date = datetime.now().strftime("%Y-%m-%d")
        
        # Create invoice
        cursor.execute("""
            INSERT INTO invoices (invoice_number, invoice_date, customer_id, subtotal, 
                                discount_amount, tax_amount, total_amount, payment_method)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (invoice_number, invoice_date, customer_id, subtotal, discount_amount, 
              tax_amount, total_amount, payment_method))
        
        invoice_id = cursor.lastrowid
        
        # Create invoice items
        for item in invoice_items:
            line_total = item['quantity'] * item['unit_price']
            cursor.execute("""
                INSERT INTO invoice_items (invoice_id, service_name, quantity, unit_price, line_total)
                VALUES (?, ?, ?, ?, ?)
            """, (invoice_id, item['service_name'], item['quantity'], item['unit_price'], line_total))
        
        conn.commit()
        conn.close()
        
        return invoice_id
    
    def get_invoice_details(self, invoice_id: int) -> Optional[Dict]:
        """Get complete invoice details including customer and items."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get invoice and customer data
        cursor.execute("""
            SELECT i.*, c.name as customer_name, c.kfz_kennzeichen, c.tel_number
            FROM invoices i
            JOIN customers c ON i.customer_id = c.id
            WHERE i.id = ?
        """, (invoice_id,))
        
        invoice_data = cursor.fetchone()
        if not invoice_data:
            conn.close()
            return None
        
        invoice = dict(invoice_data)
        
        # Get invoice items
        cursor.execute("""
            SELECT * FROM invoice_items WHERE invoice_id = ? ORDER BY id
        """, (invoice_id,))
        
        items = [dict(row) for row in cursor.fetchall()]
        invoice['items'] = items
        
        conn.close()
        return invoice
    
    def get_customer_history(self, customer_id: int) -> List[Dict]:
        """Get invoice history for a customer."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, invoice_number, invoice_date, total_amount, payment_method
            FROM invoices 
            WHERE customer_id = ? 
            ORDER BY invoice_date DESC
        """, (customer_id,))
        
        results = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in results]

