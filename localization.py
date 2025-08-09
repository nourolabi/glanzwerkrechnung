"""
Localization module for Glanzwerk Rheinland Invoicing System
Supports German (DE) and Arabic (AR) languages with RTL support.
"""

# German translations
TRANSLATIONS_DE = {
    # Main interface
    "app_title": "Glanzwerk Rheinland - Rechnungssystem",
    "language": "Sprache",
    "customer_info": "Kundendaten",
    "customer_name": "Kundenname",
    "kfz_kennzeichen": "KFZ-Kennzeichen",
    "tel_number": "Telefonnummer (optional)",
    
    # Services
    "services": "Leistungen",
    "service_name": "Leistung",
    "quantity": "Anzahl",
    "unit_price": "Einzelpreis (€)",
    "line_total": "Gesamt",
    "add_service": "Leistung hinzufügen",
    "remove_service": "Entfernen",
    "custom_service": "Neue Leistung",
    
    # Invoice details
    "invoice_details": "Rechnungsdetails",
    "discount": "Rabatt",
    "discount_type": "Rabatt-Art",
    "discount_percent": "Prozent (%)",
    "discount_fixed": "Fester Betrag (€)",
    "payment_method": "Zahlungsart",
    "payment_bar": "Bar",
    "payment_card": "Karte",
    "payment_transfer": "Überweisung",
    "payment_paypal": "PayPal",
    
    # Totals
    "subtotal": "Zwischensumme",
    "discount_amount": "Rabatt",
    "tax_amount": "MwSt. (19%)",
    "total_amount": "Gesamt inkl. MwSt.",
    
    # Actions
    "generate_invoice": "Rechnung erstellen",
    "download_pdf": "PDF herunterladen",
    "clear_form": "Formular leeren",
    
    # Messages
    "invoice_generated": "Rechnung erfolgreich erstellt!",
    "error_customer_required": "Kundenname und KFZ-Kennzeichen sind erforderlich.",
    "error_no_services": "Mindestens eine Leistung muss hinzugefügt werden.",
    "error_invalid_price": "Ungültiger Preis eingegeben.",
    "error_invalid_quantity": "Ungültige Anzahl eingegeben.",
    
    # Customer history
    "customer_history": "Kundenhistorie",
    "previous_invoices": "Frühere Rechnungen",
    "invoice_number": "Rechnungsnummer",
    "invoice_date": "Datum",
    "total": "Betrag",
    "no_history": "Keine früheren Rechnungen gefunden.",
    
    # Reports
    "reports": "Berichte",
    "daily_report": "Tagesbericht",
    "monthly_report": "Monatsbericht",
    "top_services": "Top-Leistungen",
    "invoice_count": "Anzahl Rechnungen"
}

# Arabic translations
TRANSLATIONS_AR = {
    # Main interface
    "app_title": "جلانزفيرك راينلاند - نظام الفواتير",
    "language": "اللغة",
    "customer_info": "بيانات العميل",
    "customer_name": "اسم العميل",
    "kfz_kennzeichen": "رقم لوحة السيارة",
    "tel_number": "رقم الهاتف (اختياري)",
    
    # Services
    "services": "الخدمات",
    "service_name": "الخدمة",
    "quantity": "الكمية",
    "unit_price": "السعر الفردي (€)",
    "line_total": "المجموع",
    "add_service": "إضافة خدمة",
    "remove_service": "إزالة",
    "custom_service": "خدمة جديدة",
    
    # Invoice details
    "invoice_details": "تفاصيل الفاتورة",
    "discount": "الخصم",
    "discount_type": "نوع الخصم",
    "discount_percent": "نسبة مئوية (%)",
    "discount_fixed": "مبلغ ثابت (€)",
    "payment_method": "طريقة الدفع",
    "payment_bar": "نقداً",
    "payment_card": "بطاقة",
    "payment_transfer": "تحويل بنكي",
    "payment_paypal": "باي بال",
    
    # Totals
    "subtotal": "المجموع الفرعي",
    "discount_amount": "الخصم",
    "tax_amount": "ضريبة القيمة المضافة (19%)",
    "total_amount": "المجموع شامل الضريبة",
    
    # Actions
    "generate_invoice": "إنشاء فاتورة",
    "download_pdf": "تحميل PDF",
    "clear_form": "مسح النموذج",
    
    # Messages
    "invoice_generated": "تم إنشاء الفاتورة بنجاح!",
    "error_customer_required": "اسم العميل ورقم لوحة السيارة مطلوبان.",
    "error_no_services": "يجب إضافة خدمة واحدة على الأقل.",
    "error_invalid_price": "تم إدخال سعر غير صحيح.",
    "error_invalid_quantity": "تم إدخال كمية غير صحيحة.",
    
    # Customer history
    "customer_history": "تاريخ العميل",
    "previous_invoices": "الفواتير السابقة",
    "invoice_number": "رقم الفاتورة",
    "invoice_date": "التاريخ",
    "total": "المبلغ",
    "no_history": "لم يتم العثور على فواتير سابقة.",
    
    # Reports
    "reports": "التقارير",
    "daily_report": "تقرير يومي",
    "monthly_report": "تقرير شهري",
    "top_services": "أفضل الخدمات",
    "invoice_count": "عدد الفواتير"
}


class LocalizationManager:
    def __init__(self, default_language: str = "de"):
        """Initialize localization manager."""
        self.current_language = default_language
        self.translations = {
            "de": TRANSLATIONS_DE,
            "ar": TRANSLATIONS_AR
        }
    
    def set_language(self, language: str):
        """Set current language."""
        if language in self.translations:
            self.current_language = language
    
    def get_text(self, key: str) -> str:
        """Get translated text for current language."""
        return self.translations[self.current_language].get(key, key)
    
    def is_rtl(self) -> bool:
        """Check if current language is RTL."""
        return self.current_language == "ar"
    
    def get_available_languages(self) -> dict:
        """Get available languages."""
        return {
            "de": "Deutsch",
            "ar": "العربية"
        }

