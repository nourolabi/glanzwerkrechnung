# Glanzwerk Rheinland Invoicing System

A comprehensive invoicing system for Glanzwerk Rheinland car wash services, available in both web and desktop variants.

## Features

- **Multilingual Support**: German (DE) and Arabic (AR) with RTL support
- **Customer Management**: Automatic customer data retrieval by license plate
- **Service Catalog**: Predefined services with customizable pricing
- **Invoice Generation**: Professional PDF invoices matching company branding
- **Flexible Pricing**: Support for custom services, quantities, and discounts
- **Multiple Payment Methods**: Cash, Card, Bank Transfer, PayPal
- **Customer History**: Track previous invoices per customer
- **Automatic Numbering**: Sequential invoice numbering starting from 1001

## System Variants

### Web Application (Streamlit)
- **Technology**: Streamlit framework
- **Deployment**: Streamlit Cloud with public URL
- **Access**: Browser-based, no installation required
- **Database**: SQLite (can be upgraded to PostgreSQL for production)

### Desktop Application (Windows)
- **Technology**: Python with tkinter GUI
- **Deployment**: Portable .exe file
- **Access**: Local Windows application
- **Database**: Local SQLite database

## Installation

### Web Application

1. Clone the repository:
```bash
git clone <repository-url>
cd glanzwerk_invoicing
```

2. Install dependencies:
```bash
cd streamlit_app
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

### Desktop Application

1. Ensure Python 3.11+ is installed
2. Install required packages:
```bash
pip install fpdf2 Pillow
```

3. Run the application:
```bash
cd desktop_app
python main.py
```

## Project Structure

```
glanzwerk_invoicing/
├── streamlit_app/          # Web application
│   ├── app.py             # Main Streamlit application
│   └── requirements.txt   # Python dependencies
├── desktop_app/           # Desktop application
│   └── main.py           # Main tkinter application
├── shared/               # Shared modules
│   ├── database.py       # Database operations
│   ├── pdf_generator.py  # PDF generation
│   └── localization.py   # Language support
├── assets/               # Static assets
│   ├── Glanzwerk_logo_optimized_under_1MB.png
│   └── Rechnungglanzword.docx
└── docs/                 # Documentation
```

## Database Schema

### Tables

#### customers
- `id`: Primary key
- `name`: Customer name
- `kfz_kennzeichen`: Vehicle license plate (unique)
- `tel_number`: Phone number (optional)

#### services
- `id`: Primary key
- `name`: Service name (unique)
- `standard_price`: Default price

#### invoices
- `id`: Primary key
- `invoice_number`: Unique invoice number
- `invoice_date`: Invoice creation date
- `due_date`: Payment due date (optional)
- `customer_id`: Foreign key to customers
- `subtotal`: Sum before discount and tax
- `discount_amount`: Applied discount
- `tax_amount`: Tax amount (19% MwSt)
- `total_amount`: Final total
- `payment_method`: Payment method

#### invoice_items
- `id`: Primary key
- `invoice_id`: Foreign key to invoices
- `service_name`: Service description
- `quantity`: Service quantity
- `unit_price`: Price per unit
- `line_total`: Line total (quantity × unit_price)

## Usage

### Creating an Invoice

1. **Customer Information**:
   - Enter KFZ-Kennzeichen (license plate)
   - Customer name will auto-populate if existing
   - Add phone number if desired

2. **Add Services**:
   - Select from predefined service catalog, or
   - Add custom services with manual pricing
   - Adjust quantities and prices as needed

3. **Apply Discounts** (optional):
   - Choose percentage or fixed amount discount
   - System automatically recalculates totals

4. **Select Payment Method**:
   - Choose from: Bar, Karte, Überweisung, PayPal

5. **Generate Invoice**:
   - Click "Rechnung erstellen" to save to database
   - Click "PDF herunterladen/erstellen" to generate PDF

### PDF Output

Generated PDFs include:
- Company logo and branding
- Customer and vehicle information
- Itemized service list with quantities and prices
- Tax calculations (19% MwSt)
- Payment method and terms
- Professional layout matching company template

## Configuration

### Default Services

The system comes pre-configured with these services:
- Außenreinigung per Hand (€25.00)
- Felgenreinigung & Flugrostentfernung (€15.00)
- Innenraumreinigung (€30.00)
- Lederreinigung & -pflege (€40.00)
- Lederreparatur (€60.00)
- Polster- & Teppichreinigung (€35.00)
- Scheibenreinigung innen & außen (€20.00)
- Lackpolitur & Glanzversiegelung (€80.00)
- Nano-Keramik-Versiegelung (€150.00)
- Motorraumreinigung (€45.00)
- Geruchsneutralisierung & Ozonbehandlung (€50.00)
- Tierhaarentfernung (€25.00)
- Hagelschaden- und Dellenentfernung (€100.00)
- Auto Folieren (€200.00)
- Abhol- und Bringservice (€30.00)
- Innen- & Außenreinigung (€70.00)
- GlanzWerk Premium (€149.00)

### Company Information

- **Name**: Glanzwerk Rheinland
- **Address**: Krasnaer Str. 1, 56566 Neuwied, Deutschland
- **Tax Rate**: 19% MwSt (German VAT)
- **Invoice Numbering**: Starts at 1001, auto-increments

## Deployment

### Streamlit Cloud Deployment

1. Push code to GitHub repository
2. Connect repository to Streamlit Cloud
3. Deploy with automatic public URL
4. Configure environment variables if needed

### Desktop Distribution

1. Use PyInstaller to create executable:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

2. Include assets folder with executable
3. Distribute as portable application

## Support

For technical support or feature requests, please contact the development team.

## License

This software is proprietary to Glanzwerk Rheinland. All rights reserved.

