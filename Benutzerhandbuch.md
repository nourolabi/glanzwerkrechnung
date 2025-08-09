# Benutzerhandbuch - Glanzwerk Rheinland Rechnungssystem

## Inhaltsverzeichnis

1. [Einführung](#einführung)
2. [Systemanforderungen](#systemanforderungen)
3. [Installation und Setup](#installation-und-setup)
4. [Erste Schritte](#erste-schritte)
5. [Rechnung erstellen](#rechnung-erstellen)
6. [Kundenhistorie verwalten](#kundenhistorie-verwalten)
7. [Berichte und Auswertungen](#berichte-und-auswertungen)
8. [Spracheinstellungen](#spracheinstellungen)
9. [Fehlerbehebung](#fehlerbehebung)
10. [Kontakt und Support](#kontakt-und-support)

## Einführung

Das Glanzwerk Rheinland Rechnungssystem ist eine speziell für Ihr Autowaschunternehmen entwickelte Software zur schnellen und professionellen Erstellung von Rechnungen. Das System unterstützt sowohl deutsche als auch arabische Sprache und bietet eine intuitive Benutzeroberfläche für den täglichen Einsatz.

### Hauptfunktionen

- **Professionelle Rechnungserstellung**: Automatische Generierung von PDF-Rechnungen im Corporate Design
- **Kundenverwaltung**: Automatische Speicherung und Wiederverwendung von Kundendaten
- **Leistungskatalog**: Vordefinierte Dienstleistungen mit anpassbaren Preisen
- **Mehrsprachigkeit**: Vollständige Unterstützung für Deutsch und Arabisch (RTL)
- **Flexible Preisgestaltung**: Individuelle Preise, Mengen und Rabatte
- **Automatische Berechnungen**: MwSt., Rabatte und Gesamtsummen werden automatisch berechnet

## Systemanforderungen

### Web-Version (Streamlit)
- **Browser**: Chrome, Firefox, Safari oder Edge (aktuelle Version)
- **Internetverbindung**: Erforderlich für den Zugriff auf die Web-Anwendung
- **Betriebssystem**: Windows, macOS, Linux (browserbasiert)

### Desktop-Version (Windows)
- **Betriebssystem**: Windows 10 oder höher
- **Arbeitsspeicher**: Mindestens 4 GB RAM
- **Festplattenspeicher**: 100 MB freier Speicherplatz
- **Bildschirmauflösung**: Mindestens 1024x768 Pixel

## Installation und Setup

### Web-Version

Die Web-Version erfordert keine Installation. Öffnen Sie einfach die bereitgestellte URL in Ihrem Browser:

```
https://glanzwerk-app.streamlit.app
```

### Desktop-Version

1. **Download**: Laden Sie die `GlanzwerkRechnungssystem.exe` Datei herunter
2. **Installation**: Keine Installation erforderlich - die Anwendung ist portabel
3. **Ausführung**: Doppelklicken Sie auf die .exe-Datei zum Starten
4. **Erststart**: Beim ersten Start wird automatisch eine Datenbank erstellt

### Datenbank-Setup

Das System erstellt automatisch eine SQLite-Datenbank mit vordefinierten Dienstleistungen:

- Außenreinigung per Hand (25,00€)
- Felgenreinigung & Flugrostentfernung (15,00€)
- Innenraumreinigung (30,00€)
- Lederreinigung & -pflege (40,00€)
- Und weitere...

## Erste Schritte

### Benutzeroberfläche verstehen

Die Anwendung ist in mehrere Bereiche unterteilt:

1. **Sprachauswahl**: Wechsel zwischen Deutsch und Arabisch
2. **Kundendaten**: Eingabe von Kundeninformationen
3. **Leistungen**: Auswahl und Hinzufügung von Dienstleistungen
4. **Rechnungsdetails**: Rabatte und Zahlungsart
5. **Aktionen**: Rechnung erstellen und PDF generieren

### Grundlegende Navigation

- **Tabs**: Wechseln Sie zwischen "Rechnung erstellen", "Kundenhistorie" und "Berichte"
- **Eingabefelder**: Klicken Sie in die Felder und geben Sie die gewünschten Daten ein
- **Dropdown-Menüs**: Klicken Sie auf die Pfeile, um Optionen auszuwählen
- **Buttons**: Klicken Sie auf die Schaltflächen, um Aktionen auszuführen



## Rechnung erstellen

### Schritt 1: Kundendaten eingeben

1. **KFZ-Kennzeichen eingeben**:
   - Geben Sie das Kennzeichen des Fahrzeugs ein (z.B. "NW-GL 123")
   - Das System prüft automatisch, ob der Kunde bereits existiert
   - Bei bekannten Kunden werden Name und Telefonnummer automatisch ausgefüllt

2. **Kundenname**:
   - Bei neuen Kunden: Geben Sie den vollständigen Namen ein
   - Bei bekannten Kunden: Der Name wird automatisch angezeigt
   - Sie können den Namen bei Bedarf korrigieren

3. **Telefonnummer (optional)**:
   - Geben Sie die Telefonnummer des Kunden ein
   - Dieses Feld ist optional, aber empfohlen für die Kundenverwaltung

### Schritt 2: Leistungen hinzufügen

#### Vordefinierte Leistungen verwenden

1. **Leistung auswählen**:
   - Klicken Sie auf das Dropdown-Menü "Leistung"
   - Wählen Sie eine der vordefinierten Dienstleistungen aus
   - Der Standardpreis wird automatisch eingetragen

2. **Anzahl anpassen**:
   - Ändern Sie die Anzahl bei Bedarf (Standard: 1,0)
   - Verwenden Sie Dezimalzahlen für Teilmengen (z.B. 0,5)

3. **Preis anpassen**:
   - Der Standardpreis wird automatisch eingetragen
   - Sie können den Preis individuell anpassen
   - Geben Sie den Preis ohne Währungszeichen ein

4. **Leistung hinzufügen**:
   - Klicken Sie auf "Leistung hinzufügen"
   - Die Leistung erscheint in der Liste "Aktuelle Leistungen"

#### Neue Leistungen erstellen

1. **Leistungsname eingeben**:
   - Geben Sie im Feld "Neue Leistung" den Namen der Dienstleistung ein
   - Beispiel: "Spezialreinigung Cabrio-Verdeck"

2. **Anzahl und Preis festlegen**:
   - Geben Sie die gewünschte Anzahl ein
   - Geben Sie den Preis für diese spezielle Leistung ein

3. **Hinzufügen**:
   - Klicken Sie auf "Hinzufügen"
   - Die neue Leistung wird zur Rechnung hinzugefügt

#### Leistungen verwalten

- **Leistungen anzeigen**: Alle hinzugefügten Leistungen werden in der Tabelle angezeigt
- **Leistungen entfernen**: Wählen Sie eine Leistung aus und klicken Sie auf "Entfernen"
- **Automatische Berechnung**: Zwischensummen werden automatisch berechnet

### Schritt 3: Rabatte anwenden (optional)

1. **Rabatt-Art wählen**:
   - **Prozent (%)**: Rabatt als Prozentsatz der Zwischensumme
   - **Fester Betrag (€)**: Rabatt als fester Euro-Betrag

2. **Rabatt eingeben**:
   - Bei Prozent: Geben Sie den Prozentsatz ein (z.B. 10 für 10%)
   - Bei festem Betrag: Geben Sie den Euro-Betrag ein (z.B. 15,00)

3. **Automatische Berechnung**:
   - Der Rabatt wird automatisch von der Zwischensumme abgezogen
   - Die MwSt. wird auf den reduzierten Betrag berechnet

### Schritt 4: Zahlungsart auswählen

Wählen Sie die gewünschte Zahlungsart aus:
- **Bar**: Barzahlung
- **Karte**: Kartenzahlung (EC/Kreditkarte)
- **Überweisung**: Banküberweisung
- **PayPal**: PayPal-Zahlung

### Schritt 5: Rechnung erstellen

1. **Rechnung erstellen**:
   - Klicken Sie auf "Rechnung erstellen"
   - Das System prüft alle Eingaben auf Vollständigkeit
   - Bei Erfolg wird eine Bestätigung angezeigt

2. **PDF generieren**:
   - Nach erfolgreicher Erstellung erscheint der Button "PDF herunterladen"
   - Klicken Sie darauf, um die PDF-Rechnung zu erstellen
   - Die PDF wird automatisch heruntergeladen

3. **Formular zurücksetzen**:
   - Klicken Sie auf "Formular leeren", um eine neue Rechnung zu beginnen
   - Alle Eingaben werden gelöscht

### Automatische Funktionen

#### Rechnungsnummerierung
- Rechnungen werden automatisch nummeriert (Start: 1001)
- Die Nummerierung ist fortlaufend und eindeutig
- Das Datum wird automatisch auf heute gesetzt

#### Steuerberechnung
- MwSt. wird automatisch mit 19% berechnet
- Die Berechnung erfolgt auf den Nettobetrag (nach Rabatt)
- Alle Beträge werden auf 2 Dezimalstellen gerundet

#### Datenspeicherung
- Kundendaten werden automatisch gespeichert
- Rechnungen werden in der Datenbank archiviert
- Bei erneutem Eingeben des KFZ-Kennzeichens werden Kundendaten automatisch geladen


## Kundenhistorie verwalten

### Kundenhistorie aufrufen

1. **Tab wechseln**: Klicken Sie auf den Tab "Kundenhistorie"
2. **KFZ-Kennzeichen eingeben**: Geben Sie das Kennzeichen des gewünschten Kunden ein
3. **Suche starten**: Die Historie wird automatisch angezeigt

### Informationen in der Kundenhistorie

Die Kundenhistorie zeigt folgende Informationen:
- **Kundenname**: Vollständiger Name des Kunden
- **KFZ-Kennzeichen**: Fahrzeugkennzeichen
- **Rechnungshistorie**: Liste aller bisherigen Rechnungen

#### Rechnungsdetails
Für jede Rechnung werden angezeigt:
- **Rechnungsnummer**: Eindeutige Nummer der Rechnung
- **Datum**: Erstellungsdatum der Rechnung
- **Gesamtbetrag**: Endbetrag inkl. MwSt.
- **Zahlungsart**: Verwendete Zahlungsmethode

### Kundenhistorie nutzen

- **Schnelle Übersicht**: Sehen Sie auf einen Blick alle Transaktionen eines Kunden
- **Nachverfolgung**: Verfolgen Sie die Servicehistorie für besseren Kundenservice
- **Reklamationen**: Finden Sie schnell Details zu früheren Rechnungen

## Berichte und Auswertungen

### Verfügbare Berichte

Das System bietet verschiedene Auswertungsmöglichkeiten:

1. **Tagesberichte**: Übersicht über alle Rechnungen eines Tages
2. **Monatsberichte**: Zusammenfassung der monatlichen Umsätze
3. **Top-Leistungen**: Meistgebuchte Dienstleistungen
4. **Rechnungsanzahl**: Statistiken über die Anzahl erstellter Rechnungen

### Berichte erstellen

1. **Tab öffnen**: Klicken Sie auf den Tab "Berichte"
2. **Zeitraum wählen**: Wählen Sie den gewünschten Zeitraum aus
3. **Bericht generieren**: Klicken Sie auf den entsprechenden Bericht-Button

*Hinweis: Die Berichtsfunktionen werden in einer zukünftigen Version vollständig implementiert.*

## Spracheinstellungen

### Sprache wechseln

Das System unterstützt zwei Sprachen:
- **Deutsch**: Standardsprache für deutsche Benutzer
- **Arabisch**: Vollständige Übersetzung mit RTL-Unterstützung

#### Sprachwechsel durchführen

1. **Sprachauswahl finden**: Die Sprachauswahl befindet sich in der Seitenleiste (Web) oder oben im Fenster (Desktop)
2. **Sprache auswählen**: Klicken Sie auf "Deutsch" oder "العربية"
3. **Automatische Umstellung**: Die Benutzeroberfläche wechselt sofort zur gewählten Sprache

### Arabische Sprache (RTL)

Bei Auswahl der arabischen Sprache:
- **RTL-Layout**: Die Benutzeroberfläche wird von rechts nach links angezeigt
- **Arabische Texte**: Alle Beschriftungen und Menüs werden auf Arabisch angezeigt
- **Eingabefelder**: Texteingabe erfolgt von rechts nach links
- **Navigation**: Menüs und Buttons sind gespiegelt angeordnet

### Sprachspezifische Funktionen

#### Deutsche Sprache
- Vollständige deutsche Übersetzung aller Menüs und Texte
- Deutsche Formatierung für Datum und Währung
- Deutsche Tastaturunterstützung

#### Arabische Sprache
- Vollständige arabische Übersetzung
- RTL-Textrichtung (Rechts-nach-Links)
- Arabische Zahlenformate
- Angepasste Menüführung für arabische Benutzer

## Fehlerbehebung

### Häufige Probleme und Lösungen

#### Problem: PDF wird nicht erstellt
**Mögliche Ursachen:**
- Keine Rechnung wurde erstellt
- Fehlende Berechtigung zum Speichern

**Lösungen:**
1. Stellen Sie sicher, dass Sie zuerst auf "Rechnung erstellen" geklickt haben
2. Überprüfen Sie, ob alle Pflichtfelder ausgefüllt sind
3. Versuchen Sie, die PDF in einem anderen Ordner zu speichern

#### Problem: Kundendaten werden nicht automatisch geladen
**Mögliche Ursachen:**
- KFZ-Kennzeichen wurde noch nie verwendet
- Tippfehler im Kennzeichen

**Lösungen:**
1. Überprüfen Sie die Schreibweise des Kennzeichens
2. Bei neuen Kunden ist dies normal - geben Sie die Daten manuell ein

#### Problem: Berechnung ist falsch
**Mögliche Ursachen:**
- Falsche Eingabe von Preisen oder Mengen
- Rabatt wurde nicht korrekt angewendet

**Lösungen:**
1. Überprüfen Sie alle eingegebenen Werte
2. Kontrollieren Sie die Rabatt-Einstellungen
3. Die MwSt. wird automatisch mit 19% berechnet

#### Problem: Sprache wechselt nicht
**Mögliche Ursachen:**
- Browser-Cache (Web-Version)
- Temporärer Fehler

**Lösungen:**
1. Aktualisieren Sie die Seite (Web-Version)
2. Starten Sie die Anwendung neu (Desktop-Version)

### Datenbank-Probleme

#### Datenbank ist beschädigt
**Symptome:**
- Anwendung startet nicht
- Fehlermeldungen beim Speichern

**Lösungen:**
1. **Desktop-Version**: Löschen Sie die Datei `glanzwerk_invoicing.db` im Anwendungsordner
2. **Web-Version**: Kontaktieren Sie den Support
3. Die Datenbank wird beim nächsten Start neu erstellt

#### Daten gehen verloren
**Vorbeugung:**
- **Desktop-Version**: Erstellen Sie regelmäßig Backups der `glanzwerk_invoicing.db` Datei
- **Web-Version**: Daten werden automatisch gesichert

### Performance-Probleme

#### Anwendung läuft langsam
**Mögliche Ursachen:**
- Große Datenbank
- Wenig Arbeitsspeicher

**Lösungen:**
1. Schließen Sie andere Programme
2. Starten Sie die Anwendung neu
3. Bei der Desktop-Version: Überprüfen Sie den verfügbaren Speicherplatz

## Kontakt und Support

### Technischer Support

Bei technischen Problemen oder Fragen wenden Sie sich an:

**E-Mail**: support@glanzwerk-rheinland.de
**Telefon**: +49 171 1858241
**Geschäftszeiten**: Montag bis Freitag, 9:00 - 17:00 Uhr

### Häufig gestellte Fragen (FAQ)

**F: Kann ich eigene Dienstleistungen hinzufügen?**
A: Ja, Sie können bei jeder Rechnung individuelle Leistungen mit eigenem Namen und Preis hinzufügen.

**F: Werden meine Daten automatisch gesichert?**
A: Bei der Web-Version ja. Bei der Desktop-Version sollten Sie regelmäßig die Datenbankdatei sichern.

**F: Kann ich Rechnungen nachträglich ändern?**
A: Nein, erstellte Rechnungen können nicht geändert werden. Sie können jedoch eine neue Rechnung mit korrigierten Daten erstellen.

**F: Wie kann ich alte Rechnungen finden?**
A: Verwenden Sie die Kundenhistorie-Funktion, um alle Rechnungen eines Kunden anzuzeigen.

**F: Unterstützt das System andere Steuersätze?**
A: Das System ist für den deutschen Markt mit 19% MwSt. konfiguriert. Andere Steuersätze sind derzeit nicht verfügbar.

### Feedback und Verbesserungsvorschläge

Wir freuen uns über Ihr Feedback zur Verbesserung des Systems:

**E-Mail**: feedback@glanzwerk-rheinland.de

Teilen Sie uns mit:
- Welche Funktionen Sie vermissen
- Welche Arbeitsabläufe verbessert werden könnten
- Welche Probleme Sie beim täglichen Einsatz haben

---

**Version**: 1.0
**Letzte Aktualisierung**: August 2025
**© 2025 Glanzwerk Rheinland - Alle Rechte vorbehalten**

