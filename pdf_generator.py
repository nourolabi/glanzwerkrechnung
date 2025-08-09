"""
PDF Generator module for Glanzwerk Rheinland Invoicing System
Generates pixel-perfect PDF invoices matching the Word template layout.
"""

from fpdf import FPDF
import os
from datetime import datetime
from typing import Dict, List


class GlanzwerkPDFGenerator:
    def __init__(self, logo_path: str):
        """Initialize PDF generator with logo path."""
        self.logo_path = logo_path
        self.company_address = "Krasnaer Str. 1, 56566 Neuwied, Deutschland"
        self.company_name = "Glanzwerk Rheinland"
        
    def generate_invoice_pdf(self, invoice_data: Dict, output_path: str) -> str:
        """Generate PDF invoice from invoice data."""
        pdf = FPDF()
        pdf.add_page()
        
        # Use built-in Arial font for compatibility
        font_family = 'Arial'
        
        # Header with logo and company info
        self._add_header(pdf, invoice_data, font_family)
        
        # Invoice details
        self._add_invoice_details(pdf, invoice_data, font_family)
        
        # Customer address
        self._add_customer_info(pdf, invoice_data, font_family)
        
        # Invoice title
        self._add_invoice_title(pdf, font_family)
        
        # Greeting and intro text
        self._add_greeting(pdf, font_family)
        
        # Service items table
        self._add_services_table(pdf, invoice_data, font_family)
        
        # Totals section
        self._add_totals_section(pdf, invoice_data, font_family)
        
        # Payment info
        self._add_payment_info(pdf, invoice_data, font_family)
        
        # Footer
        self._add_footer(pdf, font_family)
        
        # Save PDF
        pdf.output(output_path)
        return output_path
    
    def _add_header(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add header with logo and company information."""
        # Add logo if exists
        if os.path.exists(self.logo_path):
            try:
                pdf.image(self.logo_path, 10, 10, 40)  # Adjusted size
            except:
                pass  # Skip logo if there's an issue
        
        # Company name and address (right aligned)
        pdf.set_xy(10, 10) # Set position for company info
        pdf.set_font(font_family, 'B', 12)
        pdf.cell(0, 10, self.company_name, 0, 1, 'R')
        pdf.set_font(font_family, '', 10)
        pdf.cell(0, 5, self.company_address, 0, 1, 'R')
        pdf.ln(10)
    def _add_invoice_details(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add invoice number and date."""
        pdf.set_font(font_family, '', 10)
        
        # Invoice number and date (right aligned)
        pdf.cell(0, 5, f"Rechnungsnummer: {invoice_data['invoice_number']}", 0, 1, 'R')
        pdf.cell(0, 5, f"Rechnungsdatum: {invoice_data['invoice_date']}", 0, 1, 'R')
        
        # Due date if available
        if invoice_data.get('due_date'):
            pdf.cell(0, 5, f"Faelligkeitsdatum: {invoice_data['due_date']}", 0, 1, 'R')
        
        pdf.ln(10)
    
    def _add_customer_info(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add customer information."""
        pdf.set_font(font_family, '', 10)
        
        # Customer name and KFZ
        pdf.cell(0, 5, f"{invoice_data['customer_name']}", 0, 1)
        pdf.cell(0, 5, f"KFZ: {invoice_data['kfz_kennzeichen']}", 0, 1)
        pdf.ln(10)
    
    def _add_invoice_title(self, pdf: FPDF, font_family: str):
        """Add RECHNUNG title."""
        pdf.set_font(font_family, 'B', 16)
        pdf.cell(0, 10, 'RECHNUNG', 0, 1, 'C')
        pdf.ln(5)
    
    def _add_greeting(self, pdf: FPDF, font_family: str):
        """Add greeting text."""
        pdf.set_font(font_family, '', 10)
        pdf.cell(0, 5, 'Sehr geehrte Damen und Herren,', 0, 1)
        pdf.ln(3)
        pdf.cell(0, 5, 'vielen Dank fuer Ihre Inanspruchnahme unserer Dienstleistungen bei Glanzwerk Rheinland.', 0, 1)
        pdf.cell(0, 5, 'Nachfolgend finden Sie die Details Ihrer Rechnung:', 0, 1)
        pdf.ln(10)
    
    def _add_services_table(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add services table with items."""
        # Table headers
        pdf.set_font(font_family, 'B', 10)
        
        # Column widths
        col_widths = [80, 25, 25, 25, 25]
        headers = ['Beschreibung', 'Anzahl/Art', 'Einzelpreis', 'MwSt.', 'Gesamt']
        
        # Draw header row
        for i, header in enumerate(headers):
            pdf.cell(col_widths[i], 8, header, 1, 0, 'C')
        pdf.ln()
        
        # Table content
        pdf.set_font(font_family, '', 9)
        
        for item in invoice_data['items']:
            # Calculate values
            line_total = item['line_total']
            tax_portion = line_total * 0.19 / 1.19  # Extract tax from total
            net_amount = line_total - tax_portion
            
            # Service name
            pdf.cell(col_widths[0], 8, item['service_name'], 1, 0, 'L')
            
            # Quantity
            quantity_str = f"{item['quantity']:.0f}" if item['quantity'].is_integer() else f"{item['quantity']:.1f}"
            pdf.cell(col_widths[1], 8, quantity_str, 1, 0, 'C')
            
            # Unit price
            pdf.cell(col_widths[2], 8, f"{item['unit_price']:.2f}EUR", 1, 0, 'R')
            
            # Tax amount
            pdf.cell(col_widths[3], 8, f"{tax_portion:.2f}EUR", 1, 0, 'R')
            
            # Line total
            pdf.cell(col_widths[4], 8, f"{line_total:.2f}EUR", 1, 0, 'R')
            
            pdf.ln()
        
        pdf.ln(5)
    
    def _add_totals_section(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add totals section."""
        pdf.set_font(font_family, 'B', 12)
        
        # Position for totals (right aligned)
        x_pos = 130
        pdf.set_x(x_pos)
        
        # Total amount
        pdf.cell(60, 8, f"Gesamt inkl. MwSt. {invoice_data['total_amount']:.2f}EUR", 0, 1, 'R')
        pdf.ln(5)
    
    def _add_payment_info(self, pdf: FPDF, invoice_data: Dict, font_family: str):
        """Add payment information."""
        pdf.set_font(font_family, '', 10)
        
        payment_methods = {
            'Bar': 'Bar',
            'Karte': 'Karte', 
            'Ueberweisung': 'Ueberweisung',
            'PayPal': 'PayPal'
        }
        
        payment_text = payment_methods.get(invoice_data['payment_method'], invoice_data['payment_method'])
        pdf.cell(0, 5, f"Bezahlung durch: {payment_text}", 0, 1)
        
        pdf.ln(3)
        pdf.cell(0, 5, 'Sofern nichts anderes angegeben ist, entspricht der Monat des', 0, 1)
        pdf.cell(0, 5, 'Rechnungsdatums dem Leistungszeitpunkt.', 0, 1)
        pdf.ln(5)
        
        pdf.cell(0, 5, 'Bei Fragen stehen wir Ihnen gerne zur Verfuegung.', 0, 1)
        pdf.cell(0, 5, 'Wir danken Ihnen fuer Ihr Vertrauen und freuen uns auf eine', 0, 1)
        pdf.cell(0, 5, 'weitere Zusammenarbeit.', 0, 1)
        pdf.ln(5)
        
        pdf.cell(0, 5, 'Mit freundlichen Gruessen, Glanzwerk Rheinland', 0, 1)
        pdf.ln(10)
    
    def _add_footer(self, pdf: FPDF, font_family: str):
        """Add footer with contact information."""
        pdf.set_font(font_family, '', 8)
        
        # Footer content
        footer_lines = [
            "Glanzwerk Rheinland                    Glanzwerk.Rheinland@gmail.com           Bankverbindung:",
            "Krasnaer Str. 1                       +49 171 1858241                         Bank: [Bank Name]",
            "56566 Neuwied                         Instagram: @glanzwerk_rheinland         IBAN: [IBAN]",
            "Deutschland                                                                   BIC: [BIC]"
        ]
        
        for line in footer_lines:
            pdf.cell(0, 4, line, 0, 1)
    
    def get_invoice_filename(self, customer_name: str, invoice_date: str) -> str:
        """Generate standardized filename for invoice PDF."""
        # Clean customer name for filename
        clean_name = "".join(c for c in customer_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        clean_name = clean_name.replace(' ', '_')
        
        return f"Rechnung_{clean_name}_{invoice_date}.pdf"

