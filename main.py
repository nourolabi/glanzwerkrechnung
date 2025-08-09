"""
Desktop Application for Glanzwerk Rheinland Invoicing System
Built with tkinter for Windows deployment.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sys
import os
from datetime import datetime
import tempfile

# Add parent directory to path to import shared modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.database import DatabaseManager
from shared.pdf_generator import GlanzwerkPDFGenerator
from shared.localization import LocalizationManager


class GlanzwerkInvoicingApp:
    def __init__(self, root):
        """Initialize the main application."""
        self.root = root
        self.root.title("Glanzwerk Rheinland - Rechnungssystem")
        self.root.geometry("1000x700")
        
        # Initialize components
        self.db = DatabaseManager()
        self.localization = LocalizationManager()
        
        # Logo path
        self.logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 
                                     "assets", "Glanzwerk_logo_optimized_under_1MB.png")
        
        # Invoice items list
        self.invoice_items = []
        self.generated_invoice_id = None
        
        # Setup UI
        self.setup_ui()
        self.load_services()
    
    def setup_ui(self):
        """Setup the user interface."""
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Language selection
        lang_frame = ttk.LabelFrame(main_frame, text="Sprache", padding="5")
        lang_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.language_var = tk.StringVar(value="de")
        ttk.Radiobutton(lang_frame, text="Deutsch", variable=self.language_var, 
                       value="de", command=self.change_language).grid(row=0, column=0, padx=(0, 10))
        ttk.Radiobutton(lang_frame, text="العربية", variable=self.language_var, 
                       value="ar", command=self.change_language).grid(row=0, column=1)
        
        # Customer information
        customer_frame = ttk.LabelFrame(main_frame, text="Kundendaten", padding="5")
        customer_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        customer_frame.columnconfigure(1, weight=1)
        customer_frame.columnconfigure(3, weight=1)
        
        ttk.Label(customer_frame, text="KFZ-Kennzeichen:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.kfz_var = tk.StringVar()
        self.kfz_entry = ttk.Entry(customer_frame, textvariable=self.kfz_var)
        self.kfz_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.kfz_entry.bind('<FocusOut>', self.on_kfz_change)
        
        ttk.Label(customer_frame, text="Kundenname:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.customer_name_var = tk.StringVar()
        ttk.Entry(customer_frame, textvariable=self.customer_name_var).grid(row=0, column=3, sticky=(tk.W, tk.E))
        
        ttk.Label(customer_frame, text="Telefon (optional):").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.tel_var = tk.StringVar()
        ttk.Entry(customer_frame, textvariable=self.tel_var).grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Services section
        services_frame = ttk.LabelFrame(main_frame, text="Leistungen", padding="5")
        services_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        services_frame.columnconfigure(0, weight=1)
        
        # Service selection
        service_select_frame = ttk.Frame(services_frame)
        service_select_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        service_select_frame.columnconfigure(0, weight=2)
        service_select_frame.columnconfigure(1, weight=1)
        service_select_frame.columnconfigure(2, weight=1)
        
        ttk.Label(service_select_frame, text="Leistung:").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(service_select_frame, text="Anzahl:").grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        ttk.Label(service_select_frame, text="Preis (€):").grid(row=0, column=2, sticky=tk.W, padx=(10, 0))
        
        self.service_var = tk.StringVar()
        self.service_combo = ttk.Combobox(service_select_frame, textvariable=self.service_var, state="readonly")
        self.service_combo.grid(row=1, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        self.service_combo.bind('<<ComboboxSelected>>', self.on_service_select)
        
        self.quantity_var = tk.DoubleVar(value=1.0)
        quantity_spinbox = ttk.Spinbox(service_select_frame, from_=0.1, to=999.9, increment=0.1, 
                                      textvariable=self.quantity_var, width=10)
        quantity_spinbox.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        self.price_var = tk.DoubleVar()
        price_spinbox = ttk.Spinbox(service_select_frame, from_=0.0, to=9999.99, increment=0.01, 
                                   textvariable=self.price_var, width=10)
        price_spinbox.grid(row=1, column=2, sticky=(tk.W, tk.E))
        
        # Add service button
        ttk.Button(service_select_frame, text="Leistung hinzufügen", 
                  command=self.add_service).grid(row=1, column=3, padx=(10, 0))
        
        # Custom service
        custom_frame = ttk.Frame(services_frame)
        custom_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(5, 0))
        custom_frame.columnconfigure(0, weight=2)
        custom_frame.columnconfigure(1, weight=1)
        custom_frame.columnconfigure(2, weight=1)
        
        ttk.Label(custom_frame, text="Neue Leistung:").grid(row=0, column=0, sticky=tk.W)
        
        self.custom_service_var = tk.StringVar()
        ttk.Entry(custom_frame, textvariable=self.custom_service_var).grid(row=1, column=0, sticky=(tk.W, tk.E), padx=(0, 10))
        
        self.custom_quantity_var = tk.DoubleVar(value=1.0)
        ttk.Spinbox(custom_frame, from_=0.1, to=999.9, increment=0.1, 
                   textvariable=self.custom_quantity_var, width=10).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        self.custom_price_var = tk.DoubleVar()
        ttk.Spinbox(custom_frame, from_=0.0, to=9999.99, increment=0.01, 
                   textvariable=self.custom_price_var, width=10).grid(row=1, column=2, sticky=(tk.W, tk.E))
        
        ttk.Button(custom_frame, text="Hinzufügen", 
                  command=self.add_custom_service).grid(row=1, column=3, padx=(10, 0))
        
        # Current items list
        items_frame = ttk.LabelFrame(main_frame, text="Aktuelle Leistungen", padding="5")
        items_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        items_frame.columnconfigure(0, weight=1)
        items_frame.rowconfigure(0, weight=1)
        
        # Treeview for items
        columns = ('service', 'quantity', 'price', 'total')
        self.items_tree = ttk.Treeview(items_frame, columns=columns, show='headings', height=6)
        
        self.items_tree.heading('service', text='Leistung')
        self.items_tree.heading('quantity', text='Anzahl')
        self.items_tree.heading('price', text='Einzelpreis')
        self.items_tree.heading('total', text='Gesamt')
        
        self.items_tree.column('service', width=300)
        self.items_tree.column('quantity', width=80)
        self.items_tree.column('price', width=100)
        self.items_tree.column('total', width=100)
        
        self.items_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(items_frame, orient=tk.VERTICAL, command=self.items_tree.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.items_tree.configure(yscrollcommand=scrollbar.set)
        
        # Remove button
        ttk.Button(items_frame, text="Ausgewählte entfernen", 
                  command=self.remove_selected_item).grid(row=1, column=0, pady=(5, 0))
        
        # Invoice details
        details_frame = ttk.LabelFrame(main_frame, text="Rechnungsdetails", padding="5")
        details_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        details_frame.columnconfigure(1, weight=1)
        details_frame.columnconfigure(3, weight=1)
        
        # Discount
        ttk.Label(details_frame, text="Rabatt-Art:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.discount_type_var = tk.StringVar(value="Prozent (%)")
        discount_combo = ttk.Combobox(details_frame, textvariable=self.discount_type_var, 
                                     values=["Prozent (%)", "Fester Betrag (€)"], state="readonly", width=15)
        discount_combo.grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(details_frame, text="Rabatt:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.discount_var = tk.DoubleVar()
        ttk.Spinbox(details_frame, from_=0.0, to=999.99, increment=0.01, 
                   textvariable=self.discount_var, width=10).grid(row=0, column=3, sticky=tk.W)
        
        # Payment method
        ttk.Label(details_frame, text="Zahlungsart:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(5, 0))
        self.payment_var = tk.StringVar(value="Bar")
        payment_combo = ttk.Combobox(details_frame, textvariable=self.payment_var, 
                                    values=["Bar", "Karte", "Überweisung", "PayPal"], state="readonly", width=15)
        payment_combo.grid(row=1, column=1, sticky=tk.W, pady=(5, 0))
        
        # Totals display
        totals_frame = ttk.LabelFrame(main_frame, text="Summen", padding="5")
        totals_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        self.totals_text = tk.Text(totals_frame, height=4, width=50, state=tk.DISABLED)
        self.totals_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Action buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        ttk.Button(button_frame, text="Rechnung erstellen", 
                  command=self.create_invoice).grid(row=0, column=0, padx=(0, 10))
        
        self.pdf_button = ttk.Button(button_frame, text="PDF erstellen", 
                                    command=self.generate_pdf, state=tk.DISABLED)
        self.pdf_button.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Button(button_frame, text="Formular leeren", 
                  command=self.clear_form).grid(row=0, column=2)
        
        # Bind events for real-time calculation
        self.quantity_var.trace('w', self.update_totals)
        self.price_var.trace('w', self.update_totals)
        self.discount_var.trace('w', self.update_totals)
        self.discount_type_var.trace('w', self.update_totals)
    
    def load_services(self):
        """Load services from database into combobox."""
        services = self.db.get_all_services()
        service_list = [f"{s['name']} - {s['standard_price']:.2f}€" for s in services]
        self.service_combo['values'] = service_list
    
    def change_language(self):
        """Change application language."""
        self.localization.set_language(self.language_var.get())
        # Update UI text - simplified for demo
        messagebox.showinfo("Sprache", f"Sprache geändert zu: {self.language_var.get()}")
    
    def on_kfz_change(self, event=None):
        """Handle KFZ-Kennzeichen change to auto-fill customer data."""
        kfz = self.kfz_var.get().strip()
        if kfz:
            customer = self.db.get_customer_by_kfz(kfz)
            if customer:
                self.customer_name_var.set(customer['name'])
                if customer['tel_number']:
                    self.tel_var.set(customer['tel_number'])
    
    def on_service_select(self, event=None):
        """Handle service selection to auto-fill price."""
        selected = self.service_var.get()
        if selected and " - " in selected:
            price_str = selected.split(" - ")[1].replace("€", "")
            try:
                price = float(price_str)
                self.price_var.set(price)
            except ValueError:
                pass
    
    def add_service(self):
        """Add selected service to invoice items."""
        if not self.service_var.get():
            messagebox.showwarning("Warnung", "Bitte wählen Sie eine Leistung aus.")
            return
        
        service_name = self.service_var.get().split(" - ")[0]
        quantity = self.quantity_var.get()
        price = self.price_var.get()
        
        if quantity <= 0 or price <= 0:
            messagebox.showwarning("Warnung", "Anzahl und Preis müssen größer als 0 sein.")
            return
        
        line_total = quantity * price
        
        item = {
            'service_name': service_name,
            'quantity': quantity,
            'unit_price': price,
            'line_total': line_total
        }
        
        self.invoice_items.append(item)
        self.update_items_display()
        self.update_totals()
        
        # Reset form
        self.service_var.set("")
        self.quantity_var.set(1.0)
        self.price_var.set(0.0)
    
    def add_custom_service(self):
        """Add custom service to invoice items."""
        service_name = self.custom_service_var.get().strip()
        quantity = self.custom_quantity_var.get()
        price = self.custom_price_var.get()
        
        if not service_name:
            messagebox.showwarning("Warnung", "Bitte geben Sie einen Leistungsnamen ein.")
            return
        
        if quantity <= 0 or price <= 0:
            messagebox.showwarning("Warnung", "Anzahl und Preis müssen größer als 0 sein.")
            return
        
        line_total = quantity * price
        
        item = {
            'service_name': service_name,
            'quantity': quantity,
            'unit_price': price,
            'line_total': line_total
        }
        
        self.invoice_items.append(item)
        self.update_items_display()
        self.update_totals()
        
        # Reset form
        self.custom_service_var.set("")
        self.custom_quantity_var.set(1.0)
        self.custom_price_var.set(0.0)
    
    def remove_selected_item(self):
        """Remove selected item from invoice."""
        selected = self.items_tree.selection()
        if not selected:
            messagebox.showwarning("Warnung", "Bitte wählen Sie eine Leistung zum Entfernen aus.")
            return
        
        # Get index of selected item
        item_index = self.items_tree.index(selected[0])
        
        # Remove from list
        del self.invoice_items[item_index]
        
        self.update_items_display()
        self.update_totals()
    
    def update_items_display(self):
        """Update the items treeview display."""
        # Clear existing items
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)
        
        # Add current items
        for item in self.invoice_items:
            self.items_tree.insert('', 'end', values=(
                item['service_name'],
                f"{item['quantity']:.1f}",
                f"{item['unit_price']:.2f}€",
                f"{item['line_total']:.2f}€"
            ))
    
    def update_totals(self, *args):
        """Update totals display."""
        if not self.invoice_items:
            self.totals_text.config(state=tk.NORMAL)
            self.totals_text.delete(1.0, tk.END)
            self.totals_text.config(state=tk.DISABLED)
            return
        
        subtotal = sum(item['line_total'] for item in self.invoice_items)
        
        # Calculate discount
        discount_value = self.discount_var.get()
        if self.discount_type_var.get() == "Prozent (%)":
            discount_amount = subtotal * (discount_value / 100)
        else:
            discount_amount = discount_value
        
        subtotal_after_discount = subtotal - discount_amount
        tax_amount = subtotal_after_discount * 0.19
        total_amount = subtotal_after_discount + tax_amount
        
        # Update display
        self.totals_text.config(state=tk.NORMAL)
        self.totals_text.delete(1.0, tk.END)
        
        totals_str = f"Zwischensumme: {subtotal:.2f}€\n"
        if discount_amount > 0:
            totals_str += f"Rabatt: -{discount_amount:.2f}€\n"
        totals_str += f"MwSt. (19%): {tax_amount:.2f}€\n"
        totals_str += f"Gesamt inkl. MwSt.: {total_amount:.2f}€"
        
        self.totals_text.insert(1.0, totals_str)
        self.totals_text.config(state=tk.DISABLED)
    
    def create_invoice(self):
        """Create invoice in database."""
        # Validate input
        if not self.customer_name_var.get().strip() or not self.kfz_var.get().strip():
            messagebox.showerror("Fehler", "Kundenname und KFZ-Kennzeichen sind erforderlich.")
            return
        
        if not self.invoice_items:
            messagebox.showerror("Fehler", "Mindestens eine Leistung muss hinzugefügt werden.")
            return
        
        try:
            # Create customer
            customer_id = self.db.get_or_create_customer(
                self.customer_name_var.get().strip(),
                self.kfz_var.get().strip(),
                self.tel_var.get().strip() or None
            )
            
            # Calculate discount amount
            subtotal = sum(item['line_total'] for item in self.invoice_items)
            discount_value = self.discount_var.get()
            if self.discount_type_var.get() == "Prozent (%)":
                discount_amount = subtotal * (discount_value / 100)
            else:
                discount_amount = discount_value
            
            # Create invoice
            invoice_id = self.db.create_invoice(
                customer_id,
                self.invoice_items,
                discount_amount,
                self.payment_var.get()
            )
            
            self.generated_invoice_id = invoice_id
            self.pdf_button.config(state=tk.NORMAL)
            
            messagebox.showinfo("Erfolg", "Rechnung erfolgreich erstellt!")
            
        except Exception as e:
            messagebox.showerror("Fehler", f"Fehler beim Erstellen der Rechnung: {str(e)}")
    
    def generate_pdf(self):
        """Generate and save PDF invoice."""
        if not self.generated_invoice_id:
            messagebox.showerror("Fehler", "Keine Rechnung zum Erstellen einer PDF vorhanden.")
            return
        
        try:
            # Get invoice details
            invoice_data = self.db.get_invoice_details(self.generated_invoice_id)
            
            if not invoice_data:
                messagebox.showerror("Fehler", "Rechnungsdaten nicht gefunden.")
                return
            
            # Initialize PDF generator
            pdf_generator = GlanzwerkPDFGenerator(self.logo_path)
            
            # Generate filename
            filename = pdf_generator.get_invoice_filename(
                invoice_data['customer_name'],
                invoice_data['invoice_date']
            )
            
            # Ask user for save location
            file_path = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf")],
                initialname=filename
            )
            
            if file_path:
                # Generate PDF
                pdf_generator.generate_invoice_pdf(invoice_data, file_path)
                messagebox.showinfo("Erfolg", f"PDF erfolgreich erstellt: {file_path}")
            
        except Exception as e:
            messagebox.showerror("Fehler", f"Fehler beim Erstellen der PDF: {str(e)}")
    
    def clear_form(self):
        """Clear the form."""
        self.kfz_var.set("")
        self.customer_name_var.set("")
        self.tel_var.set("")
        self.service_var.set("")
        self.custom_service_var.set("")
        self.quantity_var.set(1.0)
        self.price_var.set(0.0)
        self.custom_quantity_var.set(1.0)
        self.custom_price_var.set(0.0)
        self.discount_var.set(0.0)
        self.payment_var.set("Bar")
        
        self.invoice_items = []
        self.generated_invoice_id = None
        self.pdf_button.config(state=tk.DISABLED)
        
        self.update_items_display()
        self.update_totals()


def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = GlanzwerkInvoicingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

