# Development Plan for Glanzwerk Rheinland Invoicing System

## 1. System Architecture

### 1.1. Desktop Variant (Windows)

The desktop variant will be a standalone application designed for Windows operating systems, delivered as a portable `.exe` file, requiring no installation. This ensures ease of deployment and use within the Glanzwerk Rheinland facility. The core technology stack will be Python for the application logic and GUI, leveraging the `fpdf2` library for PDF generation. A local SQLite database will be used for data persistence, storing customer information, service catalogs, and invoice details. This architecture provides a robust, offline-capable solution with minimal external dependencies.

**Key Components:**

*   **Python Application:** The main executable, handling user interactions, business logic, and data management.
*   **GUI Framework:** A suitable Python GUI framework (e.g., Tkinter, PyQt, or Kivy) will be selected to build the user interface, prioritizing a clean, intuitive, and responsive design that mirrors the Glanzwerk branding.
*   **SQLite Database:** An embedded database for local data storage. This simplifies deployment as no separate database server is required.
*   **fpdf2 Library:** Utilized for generating pixel-perfect PDF invoices, ensuring the layout, typography, and branding precisely match the provided Word template.
*   **PyInstaller (or similar):** For packaging the Python application and its dependencies into a single, portable `.exe` file.

**Data Flow:**

1.  User inputs customer and service details via the GUI.
2.  Application processes data, calculates totals, and manages invoice numbering.
3.  Data is stored in the local SQLite database.
4.  Upon request, an invoice PDF is generated using `fpdf2` and saved to a predefined local directory (`Rechnungen/…`).
5.  The PDF can then be printed or digitally archived.

### 1.2. Web Variant (Streamlit)

The web variant will provide a cloud-based solution, accessible via a public URL (e.g., `https://glanzwerk-app.streamlit.app`). This offers greater accessibility and eliminates the need for local installations, making it suitable for both in-house use and potential remote access by authorized personnel. Streamlit will serve as both the frontend and backend framework, simplifying development and deployment. PDF generation will still occur server-side using `fpdf2` to maintain consistency with the desktop version's output quality.

**Key Components:**

*   **Streamlit Application:** A single-page web application handling user interface, data input, and backend logic.
*   **Streamlit Cloud:** The chosen platform for hosting and deploying the web application, providing a public-facing URL.
*   **fpdf2 Library:** Used server-side within the Streamlit application for generating PDF invoices, ensuring identical output to the desktop version.
*   **Database (TBD):** While SQLite is suitable for desktop, a more robust database solution (e.g., PostgreSQL, MySQL, or a cloud-managed database service) will be considered for the web variant to ensure scalability, concurrent access, and data integrity in a multi-user environment. For initial deployment, a simple file-based database or a cloud-hosted SQLite might be considered if Streamlit Cloud supports it and it meets performance requirements.
*   **GitHub Repository:** The entire codebase and assets will be hosted on GitHub, facilitating version control, collaboration, and direct deployment to Streamlit Cloud.

**Data Flow:**

1.  User accesses the web application via a browser.
2.  User inputs customer and service details through the Streamlit interface.
3.  Streamlit application processes data, calculates totals, and manages invoice numbering.
4.  Data is stored in the chosen backend database.
5.  Upon request, the Streamlit application triggers server-side PDF generation using `fpdf2`.
6.  The generated PDF is then made available for download or printing by the user.

**Commonalities:**

Both variants will share the same core business logic for invoice calculation, numbering, and data validation. The primary difference lies in the deployment environment and the chosen GUI/web framework. The goal is to ensure a consistent user experience and identical invoice output across both platforms.



## 2. Data Model

The data model is designed to support the core functionalities of the invoicing system, including customer management, service catalog, and invoice generation. It is based on the brief data model provided in the `pasted_content.txt` document [1], with additional considerations for completeness and relationships.

### 2.1. Entity-Relationship Diagram (Conceptual)

```mermaid
erDiagram
    CUSTOMER ||--o{ INVOICE : has
    INVOICE ||--o{ INVOICE_ITEM : contains
    SERVICE ||--o{ INVOICE_ITEM : is_part_of

    CUSTOMER {
        INTEGER id PK
        TEXT name
        TEXT kfz_kennzeichen
        TEXT tel_number
    }

    INVOICE {
        INTEGER id PK
        TEXT invoice_number
        TEXT invoice_date
        TEXT due_date
        INTEGER customer_id FK
        REAL subtotal
        REAL discount_amount
        REAL tax_amount
        REAL total_amount
        TEXT payment_method
    }

    INVOICE_ITEM {
        INTEGER id PK
        INTEGER invoice_id FK
        TEXT service_name
        REAL quantity
        REAL unit_price
        REAL line_total
    }

    SERVICE {
        INTEGER id PK
        TEXT name
        REAL standard_price
    }
```

### 2.2. Table Specifications

#### 2.2.1. `customers` Table

This table stores information about the customers of Glanzwerk Rheinland.

| Column Name    | Data Type | Description                                   | Constraints      |
| :------------- | :-------- | :-------------------------------------------- | :--------------- |
| `id`           | INTEGER   | Unique identifier for the customer            | Primary Key, Auto-increment |
| `name`         | TEXT      | Full name of the customer                     | NOT NULL         |
| `kfz_kennzeichen` | TEXT      | Vehicle registration number (KFZ-Kennzeichen) | UNIQUE, NOT NULL |
| `tel_number`   | TEXT      | Optional telephone number of the customer     | NULLABLE         |

#### 2.2.2. `services` Table

This table stores the predefined catalog of services offered by Glanzwerk Rheinland.

| Column Name    | Data Type | Description                                   | Constraints      |
| :------------- | :-------- | :-------------------------------------------- | :--------------- |
| `id`           | INTEGER   | Unique identifier for the service             | Primary Key, Auto-increment |
| `name`         | TEXT      | Name of the service (e.g., 


'Innen- & Außenreinigung') | NOT NULL, UNIQUE |
| `standard_price` | REAL      | Standard price of the service                 | NOT NULL         |

#### 2.2.3. `invoices` Table

This table stores the details of each generated invoice.

| Column Name        | Data Type | Description                                   | Constraints      |
| :----------------- | :-------- | :-------------------------------------------- | :--------------- |
| `id`               | INTEGER   | Unique identifier for the invoice             | Primary Key, Auto-increment |
| `invoice_number`   | TEXT      | Unique, automatically generated invoice number | NOT NULL, UNIQUE |
| `invoice_date`     | TEXT      | Date the invoice was generated (YYYY-MM-DD)   | NOT NULL         |
| `due_date`         | TEXT      | Due date for payment (YYYY-MM-DD), if applicable | NULLABLE         |
| `customer_id`      | INTEGER   | Foreign key referencing the `customers` table | NOT NULL, Foreign Key |
| `subtotal`         | REAL      | Sum of all line items before discount and tax | NOT NULL         |
| `discount_amount`  | REAL      | Total discount applied to the invoice         | NOT NULL (default 0.0) |
| `tax_amount`       | REAL      | Total tax amount (19% MwSt)                   | NOT NULL         |
| `total_amount`     | REAL      | Final total amount of the invoice             | NOT NULL         |
| `payment_method`   | TEXT      | Selected payment method (Bar, Karte, Überweisung, PayPal) | NOT NULL         |

#### 2.2.4. `invoice_items` Table

This table stores the individual service items included in each invoice.

| Column Name    | Data Type | Description                                   | Constraints      |
| :------------- | :-------- | :-------------------------------------------- | :--------------- |
| `id`           | INTEGER   | Unique identifier for the invoice item        | Primary Key, Auto-increment |
| `invoice_id`   | INTEGER   | Foreign key referencing the `invoices` table  | NOT NULL, Foreign Key |
| `service_name` | TEXT      | Name of the service for this item (can be free text) | NOT NULL         |
| `quantity`     | REAL      | Quantity of the service                       | NOT NULL         |
| `unit_price`   | REAL      | Unit price of the service at the time of invoicing | NOT NULL         |
| `line_total`   | REAL      | Total for this line item (quantity * unit_price) | NOT NULL         |

### References

[1] Glanzwerk Rheinland – Autowaschanlage Rechnungssystem. `/home/ubuntu/upload/pasted_content.txt`




## 3. Core Functionalities and Implementation Approach

This section details the core functionalities required for the Glanzwerk Rheinland invoicing system, as outlined in the provided specifications [1], and the proposed implementation approach for each.

### 3.1. Invoice Creation (PDF)

**Requirement:** The system must allow for quick and error-free creation of professional PDF invoices in the original Glanzwerk design. This includes support for multiple services, configurable prices/quantities, and optional discounts. The PDF generation must be highly professional, visually appealing, and optimized for printing and digital archiving.

**Implementation Approach:**

*   **User Interface:** A dedicated screen or module will be developed for invoice creation. This interface will allow users to input customer details (name, KFZ-Kennzeichen), select services from a predefined catalog, and add new services ad-hoc. Fields for quantity, unit price, and optional discount (percentage or fixed amount) will be editable.
*   **Data Capture:** Input fields will be designed for `customer_name`, `kfz_kennzeichen`. A dynamic list of service items will allow users to add multiple services. Each service item will have fields for `service_name` (pre-filled from catalog or free-text), `quantity`, and `unit_price`. A separate input for `discount` (percentage or fixed amount) will be available.
*   **Calculations:** The system will automatically calculate `subtotal`, `tax_amount` (19% MwSt), and `total_amount` based on the entered service items, quantities, prices, and discount. These calculations will be performed in real-time as the user inputs data.
*   **Invoice Numbering:** An automatic invoice numbering system will be implemented, starting from 1001 and incrementing sequentially. The system will ensure unique invoice numbers.
*   **Payment Method Selection:** A dropdown or radio button group will allow users to select the payment method (Bar, Karte, Überweisung, PayPal).
*   **PDF Generation:** The `fpdf2` library will be used for generating the PDF. The layout, colors, typography, and spacing will precisely replicate the `Rechnungglanzword.docx` template [2]. This will involve careful positioning of text, images (logo), and tables. The address `Krasnaer Str. 1, 56566 Neuwied` will be hardcoded into the PDF generation logic. No developer name will appear on the invoice.
*   **Saving and Printing:** After generation, the PDF will be saved to a specified directory (e.g., `Rechnungen/Rechnung_<Kunde>_<YYYY-MM-DD>.pdf`) and an option to print will be provided.

### 3.2. Customer Data Management

**Requirement:** The system needs to capture and manage customer data, primarily `Name` and `KFZ-Kennzeichen`.

**Implementation Approach:**

*   **Data Storage:** Customer data will be stored in the `customers` table in the database. `KFZ-Kennzeichen` will be a unique identifier to prevent duplicate entries for the same vehicle.
*   **Input Forms:** When creating an invoice, if a `KFZ-Kennzeichen` is entered that already exists in the database, the system will auto-populate the customer's name. If it's a new `KFZ-Kennzeichen`, the system will prompt for the customer's name and save it.

### 3.3. Service Catalog Management

**Requirement:** The system should have a predefined, editable service catalog and allow for ad-hoc addition of new services.

**Implementation Approach:**

*   **Predefined Catalog:** The `services` table will be pre-populated with the services listed in the specifications [1].
*   **Service Selection:** The invoice creation interface will include a mechanism (e.g., a dropdown or searchable list) to select services from this catalog. When a service is selected, its `standard_price` will automatically populate the unit price field.
*   **Ad-hoc Services:** Users will have the option to manually enter a `service_name` and `unit_price` for services not present in the predefined catalog. These ad-hoc services will be included in the `invoice_items` table for the specific invoice but will not modify the `services` catalog.
*   **Price and Quantity Editing:** For any service item on an invoice, the `quantity` and `unit_price` will be editable by the user, allowing for flexible pricing and custom service configurations.

### 3.4. Discount Application

**Requirement:** Support for optional discounts, either as a percentage or a fixed amount.

**Implementation Approach:**

*   **Input Field:** A dedicated input field for discount will be provided on the invoice creation screen. This field will allow users to specify a discount value and select whether it's a percentage or a fixed amount.
*   **Calculation Logic:** The system will apply the discount to the `subtotal` before calculating the `tax_amount` and `total_amount`. The discount will be stored in the `discount_amount` column of the `invoices` table.

### 3.5. Multilingual Support (German & Arabic)

**Requirement:** The user interface should be switchable between German (DE) and Arabic (AR), with RTL (Right-to-Left) support for Arabic.

**Implementation Approach:**

*   **Localization Files:** All user-facing text strings in the application will be externalized into separate localization files (e.g., JSON or properties files) for German and Arabic.
*   **UI Switching:** A language selection mechanism (e.g., a dropdown) will be implemented in the UI to allow users to switch between languages. Upon selection, the application will load the corresponding language file.
*   **RTL Support:** For the web variant (Streamlit), CSS styling will be used to implement RTL layout for Arabic. For the desktop variant, the chosen GUI framework's capabilities for RTL rendering will be leveraged. This includes adjusting text alignment, element positioning, and table direction.

### 3.6. Reporting (Optional)

**Requirement:** Optional reports for daily/monthly turnovers, top services, and number of invoices.

**Implementation Approach:**

*   **Data Aggregation:** SQL queries will be developed to aggregate data from the `invoices` and `invoice_items` tables to generate the required reports.
*   **Reporting Interface:** A separate section in the application will display these reports. Users will be able to specify date ranges for the reports.
*   **Visualization (Web):** For the Streamlit web variant, built-in Streamlit components or libraries like Matplotlib/Plotly will be used to visualize report data (e.g., bar charts for turnovers, pie charts for top services).

### 3.7. Customer History (Optional)

**Requirement:** Optional customer history, showing a list of past invoices per customer.

**Implementation Approach:**

*   **Customer Profile View:** A feature will be implemented to view a customer's past invoices. When a customer is selected (e.g., by `KFZ-Kennzeichen`), a list of their previous invoices, including `date`, `services`, `sum`, and `payment_method`, will be displayed. This will involve querying the `invoices` and `invoice_items` tables joined with the `customers` table.

### References

[1] Glanzwerk Rheinland – Autowaschanlage Rechnungssystem. `/home/ubuntu/upload/pasted_content.txt`
[2] Rechnungglanzword.docx. `/home/ubuntu/upload/Rechnungglanzword.docx`




## 4. UI/UX Design and Multilingual Support

This section outlines the design principles and implementation details for the user interface and user experience, with a strong emphasis on multilingual support, particularly for German and Arabic with Right-to-Left (RTL) layout.

### 4.1. Design Principles

The UI/UX design will adhere to the following principles to ensure a professional, intuitive, and efficient user experience:

*   **Modern and Clean Aesthetics:** The interface will feature a contemporary and uncluttered design, prioritizing readability and ease of navigation. This aligns with the "modern, clean" aesthetic requested in the specifications [1].
*   **Color Consistency:** The color palette will be derived directly from the `Rechnungglanzword.docx` template [2] and the provided Glanzwerk logo [3]. This ensures strong brand consistency across the application and the generated invoices. Specific colors will be extracted from the logo and document for use in UI elements.
*   **Typography:** The typography will precisely match that used in the `Rechnungglanzword.docx` [2] to maintain a consistent visual identity. Font families, sizes, and weights will be carefully selected and applied.
*   **Intuitive Workflow:** The user flow for invoice creation will follow the "Happy Path" described in the specifications [1], minimizing steps and maximizing efficiency. This includes clear input fields, logical button placements, and immediate feedback.
*   **Responsiveness (Web Variant):** For the Streamlit web application, the design will be responsive, adapting seamlessly to various screen sizes and devices (desktops, tablets, and potentially mobile phones), ensuring usability across different platforms.

### 4.2. Multilingual Implementation

As specified, the application will support German (DE) and Arabic (AR) languages, with full RTL support for Arabic.

#### 4.2.1. Text Localization

*   **Externalized Strings:** All user-facing text, including labels, button texts, messages, and dropdown options, will be stored in external localization files. These files will be structured (e.g., JSON or Python dictionaries) to allow easy access and management of translations.
*   **Dynamic Loading:** The application will dynamically load the appropriate language file based on the user's selection. This ensures that changing the language does not require a restart of the application.

#### 4.2.2. Right-to-Left (RTL) Support for Arabic

Implementing RTL support for Arabic is crucial for a natural and comfortable user experience for Arabic speakers. This involves more than just translating text; it requires adjusting the entire layout direction.

*   **Web Variant (Streamlit):**
    *   **CSS Direction Property:** The primary mechanism for RTL support in the web variant will be the CSS `direction: rtl;` property applied to the main container element. This will automatically reverse the layout of block-level elements, text alignment, and table column order.
    *   **Flexbox and Grid Layouts:** Modern CSS layout techniques like Flexbox and Grid will be used, as they inherently support `direction` property changes, making it easier to manage complex layouts in both LTR and RTL contexts.
    *   **Icon Mirroring:** Icons that convey direction (e.g., arrows for navigation) will be mirrored when the language is set to Arabic to maintain their intuitive meaning.
    *   **Input Field Alignment:** Text input fields will have their text aligned to the right when in RTL mode.

*   **Desktop Variant (Python GUI):**
    *   **GUI Framework Capabilities:** The chosen Python GUI framework will be carefully evaluated for its native or easily implementable RTL support. Most modern GUI toolkits (e.g., PyQt, Kivy) provide mechanisms to handle layout direction. This might involve setting a `layoutDirection` property or using specific RTL-aware widgets.
    *   **Widget Placement:** The placement of widgets (buttons, labels, input fields) will be adjusted to flow from right to left. For example, form labels will appear to the right of their corresponding input fields.
    *   **Text Alignment:** Text within labels, buttons, and input fields will be right-aligned.

### 4.3. Logo and Branding Integration

*   **High-Resolution Logo:** The provided high-resolution Glanzwerk logo [3] will be integrated prominently at the top of the invoices and within the application's UI, ensuring crisp and clear display.
*   **Pixel-Perfect Replication:** The invoice layout will be replicated pixel-perfectly from the `Rechnungglanzword.docx` [2], including colors, table structure, typography, and spacing. This commitment to design fidelity ensures that the digital invoices are indistinguishable from the original Word template.

### References

[1] Glanzwerk Rheinland – Autowaschanlage Rechnungssystem. `/home/ubuntu/upload/pasted_content.txt`
[2] Rechnungglanzword.docx. `/home/ubuntu/upload/Rechnungglanzword.docx`
[3] Glanzwerk_logo_optimized_under_1MB.png. `/home/ubuntu/upload/Glanzwerk_logo_optimized_under_1MB.png`




## 5. Testing Strategy

A comprehensive testing strategy will be employed to ensure the reliability, accuracy, and usability of the Glanzwerk Rheinland invoicing system. Testing will cover both the desktop and web variants, focusing on functional correctness, data integrity, and adherence to design specifications.

### 5.1. Unit Testing

*   **Purpose:** To verify the correctness of individual components or functions in isolation.
*   **Scope:** Core business logic, such as invoice calculation (subtotal, discount, tax, total), invoice number generation, and data validation rules.
*   **Tools:** Python's `unittest` or `pytest` framework will be used for writing and executing unit tests.

### 5.2. Integration Testing

*   **Purpose:** To ensure that different modules or services within the system interact correctly.
*   **Scope:** Database interactions (CRUD operations for customers, services, invoices, and invoice items), PDF generation process (ensuring data is correctly passed to `fpdf2` and the output is as expected), and integration between the UI and backend logic.

### 5.3. User Interface (UI) Testing

*   **Purpose:** To verify that the user interface functions as expected and provides a consistent and intuitive user experience.
*   **Scope:** All interactive elements (buttons, input fields, dropdowns), form submissions, navigation flows, and display of data. Special attention will be paid to multilingual UI switching and RTL layout for Arabic.
*   **Tools:** For the desktop variant, manual testing will be primary, supplemented by automated UI testing tools if the chosen GUI framework supports them. For the web variant (Streamlit), browser-based automation tools (e.g., Selenium, Playwright) can be considered for more extensive UI testing.

### 5.4. PDF Output Verification

*   **Purpose:** To ensure that the generated PDF invoices are pixel-perfect replicas of the `Rechnungglanzword.docx` template [2].
*   **Scope:** Visual inspection of layout, colors, typography, spacing, table structure, and logo placement. Automated visual regression testing tools (if available and feasible) could be used to compare generated PDFs against a golden master.
*   **Key Checks:**
    *   Correctness of all calculated fields (sums, taxes, discounts).
    *   Accurate display of customer and service details.
    *   Proper rendering of the Glanzwerk logo.
    *   Absence of developer names or other unauthorized text.
    *   Correct file naming convention (e.g., `Rechnung_<Kunde>_<YYYY-MM-DD>.pdf`).

### 5.5. Performance Testing (Web Variant)

*   **Purpose:** To assess the system's responsiveness and stability under various load conditions.
*   **Scope:** Response times for invoice generation, data retrieval, and overall application responsiveness. This will be particularly relevant for the Streamlit web application deployed on Streamlit Cloud.

### 5.6. Security Testing

*   **Purpose:** To identify and mitigate potential security vulnerabilities.
*   **Scope:** Data access controls, input validation (to prevent injection attacks), and secure storage of sensitive information. For the web variant, common web vulnerabilities (e.g., XSS, CSRF) will be considered.

### 5.7. User Acceptance Testing (UAT)

*   **Purpose:** To confirm that the system meets the user's requirements and is fit for purpose in a real-world scenario.
*   **Scope:** End-to-end testing of the entire invoice creation and management workflow by representatives from Glanzwerk Rheinland (Empfang/Service, Inhaber/Backoffice).
*   **Feedback Loop:** A structured feedback mechanism will be established to capture and address any issues or suggestions identified during UAT.

### References

[1] Glanzwerk Rheinland – Autowaschanlage Rechnungssystem. `/home/ubuntu/upload/pasted_content.txt`
[2] Rechnungglanzword.docx. `/home/ubuntu/upload/Rechnungglanzword.docx`




## 6. Documentation and Delivery Plan

This section outlines the plan for preparing comprehensive documentation and the strategy for delivering the final invoicing system to Glanzwerk Rheinland.

### 6.1. Documentation

Thorough documentation is essential for the usability, maintainability, and future development of the invoicing system. The following documents will be prepared:

#### 6.1.1. User Manual (DE, PDF)

*   **Purpose:** To guide end-users (Empfang/Service, Inhaber/Backoffice) on how to effectively use the invoicing system.
*   **Content:** Step-by-step instructions for all core functionalities, including:
    *   System setup and initial configuration (for desktop variant).
    *   Creating and managing invoices.
    *   Adding and editing service items.
    *   Applying discounts.
    *   Selecting payment methods.
    *   Generating, saving, and printing PDFs.
    *   Switching languages (DE/AR).
    *   (Optional) Using customer history and reports.
*   **Format:** PDF, written in German, with clear screenshots and visual aids.

#### 6.1.2. Technical Documentation (README.md)

*   **Purpose:** To provide developers and administrators with information necessary for understanding, maintaining, and extending the system.
*   **Content:**
    *   **System Overview:** High-level architecture of both desktop and web variants.
    *   **Installation Guide:** Detailed instructions for setting up the development environment and deploying the application (for both desktop and web).
    *   **Code Structure:** Explanation of the project directory, key modules, and their functionalities.
    *   **Database Schema:** Detailed description of the data model, including tables, columns, relationships, and data types.
    *   **API Endpoints (Web Variant):** If any explicit APIs are exposed by the Streamlit application, their documentation.
    *   **Configuration:** Explanation of configuration files and parameters.
    *   **Troubleshooting Guide:** Common issues and their resolutions.
    *   **Contribution Guidelines:** (If applicable) How to contribute to the codebase.
*   **Format:** Markdown (`README.md`) within the GitHub repository.

#### 6.1.3. Example Invoices (PDF, Optional)

*   **Purpose:** To provide concrete examples of generated invoices for verification and reference.
*   **Content:** A set of sample PDF invoices demonstrating various scenarios (e.g., single service, multiple services, discount applied, different payment methods).
*   **Format:** PDF files.

### 6.2. Delivery Plan

The final deliverables will be provided to Glanzwerk Rheinland as specified in the requirements [1].

#### 6.2.1. Executable Application (Desktop Variant)

*   **Deliverable:** A portable Windows `.exe` file.
*   **Method:** Provided via a secure download link or directly on a storage medium.

#### 6.2.2. Web Application (Streamlit Variant)

*   **Deliverable:** A public link to the deployed Streamlit application (e.g., `https://glanzwerk-app.streamlit.app`).
*   **Method:** The application will be deployed on Streamlit Cloud, and the URL will be communicated to the client.

#### 6.2.3. GitHub Repository

*   **Deliverable:** A fully populated GitHub repository containing:
    *   All source code for both desktop and web variants.
    *   All necessary assets, including the Glanzwerk logo.
    *   The `README.md` technical documentation.
*   **Method:** The repository will be made accessible to Glanzwerk Rheinland, either by granting access to a private repository or by making it public, as per client preference.

#### 6.2.4. Documentation Files

*   **Deliverable:** The User Manual (PDF) and optional example invoices (PDF).
*   **Method:** Provided alongside the executable application or via a secure download link.

### References

[1] Glanzwerk Rheinland – Autowaschanlage Rechnungssystem. `/home/ubuntu/upload/pasted_content.txt`


