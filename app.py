"""
Streamlit Web Application for Glanzwerk Rheinland Invoicing System
"""

import streamlit as st
import sys
import os
from datetime import datetime
import tempfile

# Add parent directory to path to import shared modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from shared.database import DatabaseManager
from shared.pdf_generator import GlanzwerkPDFGenerator
from shared.localization import LocalizationManager


# Page configuration
st.set_page_config(
    page_title="Glanzwerk Rheinland - Rechnungssystem",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'db' not in st.session_state:
    st.session_state.db = DatabaseManager()

if 'localization' not in st.session_state:
    st.session_state.localization = LocalizationManager()

if 'invoice_items' not in st.session_state:
    st.session_state.invoice_items = []

if 'generated_invoice_id' not in st.session_state:
    st.session_state.generated_invoice_id = None


def apply_rtl_css():
    """Apply RTL CSS for Arabic language."""
    if st.session_state.localization.is_rtl():
        st.markdown("""
        <style>
        .main .block-container {
            direction: rtl;
            text-align: right;
        }
        .stSelectbox > div > div {
            direction: rtl;
        }
        .stTextInput > div > div > input {
            direction: rtl;
            text-align: right;
        }
        .stNumberInput > div > div > input {
            direction: rtl;
            text-align: right;
        }
        .stButton > button {
            direction: rtl;
        }
        </style>
        """, unsafe_allow_html=True)


def main():
    """Main application function."""
    loc = st.session_state.localization
    
    # Language selector in sidebar
    st.sidebar.header(loc.get_text("language"))
    languages = loc.get_available_languages()
    selected_lang = st.sidebar.selectbox(
        "",
        options=list(languages.keys()),
        format_func=lambda x: languages[x],
        index=0 if loc.current_language == "de" else 1
    )
    
    if selected_lang != loc.current_language:
        loc.set_language(selected_lang)
        st.rerun()
    
    # Apply RTL CSS if needed
    apply_rtl_css()
    
    # Main title
    st.title(loc.get_text("app_title"))
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs([
        loc.get_text("generate_invoice"),
        loc.get_text("customer_history"),
        loc.get_text("reports")
    ])
    
    with tab1:
        invoice_creation_tab(loc)
    
    with tab2:
        customer_history_tab(loc)
    
    with tab3:
        reports_tab(loc)


def invoice_creation_tab(loc):
    """Invoice creation tab."""
    st.header(loc.get_text("generate_invoice"))
    
    # Customer information section
    st.subheader(loc.get_text("customer_info"))
    
    col1, col2 = st.columns(2)
    
    with col1:
        kfz_kennzeichen = st.text_input(loc.get_text("kfz_kennzeichen"))
        
        # Auto-fill customer name if KFZ exists
        customer_name = ""
        if kfz_kennzeichen:
            existing_customer = st.session_state.db.get_customer_by_kfz(kfz_kennzeichen)
            if existing_customer:
                customer_name = existing_customer['name']
        
        customer_name = st.text_input(loc.get_text("customer_name"), value=customer_name)
    
    with col2:
        tel_number = st.text_input(loc.get_text("tel_number"))
    
    # Services section
    st.subheader(loc.get_text("services"))
    
    # Service selection
    services = st.session_state.db.get_all_services()
    service_options = [""] + [f"{s['name']} - {s['standard_price']:.2f}€" for s in services]
    
    col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
    
    with col1:
        selected_service = st.selectbox(loc.get_text("service_name"), service_options)
    
    with col2:
        quantity = st.number_input(loc.get_text("quantity"), min_value=0.1, value=1.0, step=0.1)
    
    with col3:
        # Extract price from selected service or allow custom input
        default_price = 0.0
        if selected_service and selected_service != "":
            service_name = selected_service.split(" - ")[0]
            for s in services:
                if s['name'] == service_name:
                    default_price = s['standard_price']
                    break
        
        unit_price = st.number_input(loc.get_text("unit_price"), min_value=0.0, value=default_price, step=0.01)
    
    with col4:
        if st.button(loc.get_text("add_service")):
            if selected_service and selected_service != "":
                service_name = selected_service.split(" - ")[0]
                line_total = quantity * unit_price
                
                st.session_state.invoice_items.append({
                    'service_name': service_name,
                    'quantity': quantity,
                    'unit_price': unit_price,
                    'line_total': line_total
                })
                st.rerun()
    
    # Custom service input
    st.write("---")
    st.write(loc.get_text("custom_service"))
    
    col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
    
    with col1:
        custom_service_name = st.text_input("", placeholder=loc.get_text("service_name"))
    
    with col2:
        custom_quantity = st.number_input("", min_value=0.1, value=1.0, step=0.1, key="custom_qty")
    
    with col3:
        custom_price = st.number_input("", min_value=0.0, value=0.0, step=0.01, key="custom_price")
    
    with col4:
        if st.button(loc.get_text("add_service"), key="add_custom"):
            if custom_service_name and custom_price > 0:
                line_total = custom_quantity * custom_price
                
                st.session_state.invoice_items.append({
                    'service_name': custom_service_name,
                    'quantity': custom_quantity,
                    'unit_price': custom_price,
                    'line_total': line_total
                })
                st.rerun()
    
    # Display current invoice items
    if st.session_state.invoice_items:
        st.write("---")
        st.subheader("Aktuelle Leistungen" if loc.current_language == "de" else "الخدمات الحالية")
        
        for i, item in enumerate(st.session_state.invoice_items):
            col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])
            
            with col1:
                st.write(item['service_name'])
            with col2:
                st.write(f"{item['quantity']:.1f}")
            with col3:
                st.write(f"{item['unit_price']:.2f}€")
            with col4:
                st.write(f"{item['line_total']:.2f}€")
            with col5:
                if st.button(loc.get_text("remove_service"), key=f"remove_{i}"):
                    st.session_state.invoice_items.pop(i)
                    st.rerun()
    
    # Invoice details section
    st.write("---")
    st.subheader(loc.get_text("invoice_details"))
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Discount
        discount_type = st.selectbox(
            loc.get_text("discount_type"),
            [loc.get_text("discount_percent"), loc.get_text("discount_fixed")]
        )
        
        discount_value = st.number_input(
            loc.get_text("discount"),
            min_value=0.0,
            value=0.0,
            step=0.01 if discount_type == loc.get_text("discount_fixed") else 1.0
        )
    
    with col2:
        # Payment method
        payment_method = st.selectbox(
            loc.get_text("payment_method"),
            [
                loc.get_text("payment_bar"),
                loc.get_text("payment_card"),
                loc.get_text("payment_transfer"),
                loc.get_text("payment_paypal")
            ]
        )
    
    # Calculate totals
    if st.session_state.invoice_items:
        subtotal = sum(item['line_total'] for item in st.session_state.invoice_items)
        
        # Calculate discount amount
        if discount_type == loc.get_text("discount_percent"):
            discount_amount = subtotal * (discount_value / 100)
        else:
            discount_amount = discount_value
        
        subtotal_after_discount = subtotal - discount_amount
        tax_amount = subtotal_after_discount * 0.19
        total_amount = subtotal_after_discount + tax_amount
        
        # Display totals
        st.write("---")
        col1, col2 = st.columns([2, 1])
        
        with col2:
            st.write(f"**{loc.get_text('subtotal')}:** {subtotal:.2f}€")
            if discount_amount > 0:
                st.write(f"**{loc.get_text('discount_amount')}:** -{discount_amount:.2f}€")
            st.write(f"**{loc.get_text('tax_amount')}:** {tax_amount:.2f}€")
            st.write(f"**{loc.get_text('total_amount')}:** {total_amount:.2f}€")
    
    # Action buttons
    st.write("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button(loc.get_text("generate_invoice"), type="primary"):
            if not customer_name or not kfz_kennzeichen:
                st.error(loc.get_text("error_customer_required"))
            elif not st.session_state.invoice_items:
                st.error(loc.get_text("error_no_services"))
            else:
                # Map payment method back to English for database
                payment_mapping = {
                    loc.get_text("payment_bar"): "Bar",
                    loc.get_text("payment_card"): "Karte",
                    loc.get_text("payment_transfer"): "Überweisung",
                    loc.get_text("payment_paypal"): "PayPal"
                }
                
                payment_method_en = payment_mapping.get(payment_method, "Bar")
                
                # Create customer and invoice
                customer_id = st.session_state.db.get_or_create_customer(
                    customer_name, kfz_kennzeichen, tel_number
                )
                
                invoice_id = st.session_state.db.create_invoice(
                    customer_id, st.session_state.invoice_items, 
                    discount_amount, payment_method_en
                )
                
                st.session_state.generated_invoice_id = invoice_id
                st.success(loc.get_text("invoice_generated"))
                st.rerun()
    
    with col2:
        if st.session_state.generated_invoice_id:
            if st.button(loc.get_text("download_pdf")):
                generate_and_download_pdf(st.session_state.generated_invoice_id)
    
    with col3:
        if st.button(loc.get_text("clear_form")):
            st.session_state.invoice_items = []
            st.session_state.generated_invoice_id = None
            st.rerun()


def generate_and_download_pdf(invoice_id):
    """Generate and provide PDF download."""
    try:
        # Get invoice details
        invoice_data = st.session_state.db.get_invoice_details(invoice_id)
        
        if invoice_data:
            # Initialize PDF generator
            logo_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 
                                   "assets", "Glanzwerk_logo_optimized_under_1MB.png")
            
            pdf_generator = GlanzwerkPDFGenerator(logo_path)
            
            # Generate PDF in temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                pdf_path = pdf_generator.generate_invoice_pdf(invoice_data, tmp_file.name)
                
                # Read PDF content
                with open(pdf_path, 'rb') as pdf_file:
                    pdf_content = pdf_file.read()
                
                # Generate filename
                filename = pdf_generator.get_invoice_filename(
                    invoice_data['customer_name'], 
                    invoice_data['invoice_date']
                )
                
                # Provide download
                st.download_button(
                    label="📄 PDF herunterladen",
                    data=pdf_content,
                    file_name=filename,
                    mime="application/pdf"
                )
                
                # Clean up temporary file
                os.unlink(pdf_path)
        
    except Exception as e:
        st.error(f"Fehler beim Erstellen der PDF: {str(e)}")


def customer_history_tab(loc):
    """Customer history tab."""
    st.header(loc.get_text("customer_history"))
    
    kfz_search = st.text_input("KFZ-Kennzeichen suchen")
    
    if kfz_search:
        customer = st.session_state.db.get_customer_by_kfz(kfz_search)
        
        if customer:
            st.write(f"**Kunde:** {customer['name']}")
            st.write(f"**KFZ:** {customer['kfz_kennzeichen']}")
            
            history = st.session_state.db.get_customer_history(customer['id'])
            
            if history:
                st.subheader(loc.get_text("previous_invoices"))
                
                for invoice in history:
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.write(invoice['invoice_number'])
                    with col2:
                        st.write(invoice['invoice_date'])
                    with col3:
                        st.write(f"{invoice['total_amount']:.2f}€")
                    with col4:
                        st.write(invoice['payment_method'])
            else:
                st.info(loc.get_text("no_history"))
        else:
            st.warning("Kunde nicht gefunden.")


def reports_tab(loc):
    """Reports tab."""
    st.header(loc.get_text("reports"))
    st.info("Berichte-Funktionalität wird in einer zukünftigen Version implementiert.")


if __name__ == "__main__":
    main()

