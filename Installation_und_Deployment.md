# Installation und Deployment Guide - Glanzwerk Rheinland Rechnungssystem

## Übersicht

Dieses Dokument beschreibt die Installation und das Deployment des Glanzwerk Rheinland Rechnungssystems in beiden verfügbaren Varianten:

1. **Web-Anwendung (Streamlit)**: Browser-basierte Lösung
2. **Desktop-Anwendung (Windows)**: Standalone-Anwendung für Windows

## Web-Anwendung (Streamlit)

### Voraussetzungen

- Python 3.11 oder höher
- Git (für Repository-Zugriff)
- Streamlit Cloud Account (für Deployment)

### Lokale Installation

1. **Repository klonen**:
```bash
git clone <repository-url>
cd glanzwerk_invoicing
```

2. **Abhängigkeiten installieren**:
```bash
cd streamlit_app
pip install -r requirements.txt
```

3. **Anwendung starten**:
```bash
streamlit run app.py
```

Die Anwendung ist dann unter `http://localhost:8501` erreichbar.

### Deployment auf Streamlit Cloud

1. **GitHub Repository vorbereiten**:
   - Code in GitHub Repository hochladen
   - Sicherstellen, dass `requirements.txt` vorhanden ist

2. **Streamlit Cloud Setup**:
   - Bei [share.streamlit.io](https://share.streamlit.io) anmelden
   - "New app" auswählen
   - GitHub Repository verbinden
   - Branch: `main`
   - Main file path: `streamlit_app/app.py`

3. **Deployment starten**:
   - Auf "Deploy!" klicken
   - Streamlit Cloud erstellt automatisch eine öffentliche URL
   - Beispiel: `https://glanzwerk-app.streamlit.app`

### Konfiguration

#### Environment Variables (optional)
Für erweiterte Konfiguration können folgende Umgebungsvariablen gesetzt werden:

```bash
# Datenbankpfad (Standard: lokale SQLite)
DATABASE_PATH=/path/to/database.db

# Logo-Pfad
LOGO_PATH=/path/to/logo.png
```

#### Streamlit Konfiguration
Erstellen Sie eine `.streamlit/config.toml` Datei für erweiterte Einstellungen:

```toml
[server]
port = 8501
address = "0.0.0.0"

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#1f4e79"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
```

## Desktop-Anwendung (Windows)

### Entwicklungsumgebung Setup

1. **Python Installation**:
   - Python 3.11 oder höher installieren
   - Sicherstellen, dass `tkinter` verfügbar ist

2. **Abhängigkeiten installieren**:
```bash
pip install fpdf2 Pillow
```

3. **Anwendung testen**:
```bash
cd desktop_app
python main.py
```

### Executable erstellen

#### Mit PyInstaller

1. **PyInstaller installieren**:
```bash
pip install pyinstaller
```

2. **Executable erstellen**:
```bash
cd desktop_app
pyinstaller --onefile --windowed --name "GlanzwerkRechnungssystem" main.py
```

3. **Assets hinzufügen**:
```bash
# Assets-Ordner zur Distribution hinzufügen
pyinstaller --onefile --windowed --add-data "../assets;assets" --name "GlanzwerkRechnungssystem" main.py
```

#### Erweiterte PyInstaller Konfiguration

Erstellen Sie eine `main.spec` Datei für erweiterte Konfiguration:

```python
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('../assets', 'assets'), ('../shared', 'shared')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='GlanzwerkRechnungssystem',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='../assets/icon.ico'  # Optional: Icon hinzufügen
)
```

Dann ausführen:
```bash
pyinstaller main.spec
```

### Distribution

#### Portable Version
Die erstellte `.exe` Datei ist bereits portabel und benötigt keine Installation:

1. **Ordnerstruktur**:
```
GlanzwerkRechnungssystem/
├── GlanzwerkRechnungssystem.exe
├── assets/
│   └── Glanzwerk_logo_optimized_under_1MB.png
└── Benutzerhandbuch.pdf
```

2. **Verteilung**:
   - Ordner als ZIP-Archiv verpacken
   - An Endbenutzer verteilen
   - Keine Installation erforderlich

#### Installer erstellen (optional)

Mit NSIS (Nullsoft Scriptable Install System):

1. **NSIS installieren**: Download von [nsis.sourceforge.io](https://nsis.sourceforge.io)

2. **Installer-Script erstellen** (`installer.nsi`):
```nsis
!define APPNAME "Glanzwerk Rheinland Rechnungssystem"
!define COMPANYNAME "Glanzwerk Rheinland"
!define DESCRIPTION "Professionelles Rechnungssystem für Autowaschanlagen"
!define VERSIONMAJOR 1
!define VERSIONMINOR 0
!define VERSIONBUILD 0

Name "${APPNAME}"
OutFile "GlanzwerkRechnungssystem_Setup.exe"
InstallDir "$PROGRAMFILES\${COMPANYNAME}\${APPNAME}"

Page directory
Page instfiles

Section "install"
    SetOutPath $INSTDIR
    File "GlanzwerkRechnungssystem.exe"
    File /r "assets"
    File "Benutzerhandbuch.pdf"
    
    CreateDirectory "$SMPROGRAMS\${COMPANYNAME}"
    CreateShortCut "$SMPROGRAMS\${COMPANYNAME}\${APPNAME}.lnk" "$INSTDIR\GlanzwerkRechnungssystem.exe"
    CreateShortCut "$DESKTOP\${APPNAME}.lnk" "$INSTDIR\GlanzwerkRechnungssystem.exe"
SectionEnd
```

3. **Installer kompilieren**:
```bash
makensis installer.nsi
```

## Datenbank-Management

### SQLite Datenbank

#### Backup erstellen
```bash
# Desktop-Version
cp glanzwerk_invoicing.db backup_$(date +%Y%m%d).db

# Web-Version (falls lokal gehostet)
sqlite3 glanzwerk_invoicing.db ".backup backup_$(date +%Y%m%d).db"
```

#### Datenbank wiederherstellen
```bash
# Backup-Datei als neue Datenbank verwenden
cp backup_20250809.db glanzwerk_invoicing.db
```

#### Datenbank-Migration (bei Updates)
```python
# Beispiel-Migrationsskript
import sqlite3

def migrate_database(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Neue Spalte hinzufügen (Beispiel)
    try:
        cursor.execute("ALTER TABLE customers ADD COLUMN email TEXT")
        print("Migration erfolgreich")
    except sqlite3.OperationalError:
        print("Migration bereits durchgeführt")
    
    conn.commit()
    conn.close()
```

### PostgreSQL (für Produktionsumgebung)

Für größere Installationen kann PostgreSQL verwendet werden:

1. **PostgreSQL installieren**
2. **Datenbank erstellen**:
```sql
CREATE DATABASE glanzwerk_invoicing;
CREATE USER glanzwerk_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE glanzwerk_invoicing TO glanzwerk_user;
```

3. **Connection String anpassen**:
```python
# In database.py
DATABASE_URL = "postgresql://glanzwerk_user:secure_password@localhost/glanzwerk_invoicing"
```

## Sicherheit und Wartung

### Sicherheitsmaßnahmen

1. **Datenschutz**:
   - Regelmäßige Backups erstellen
   - Zugriff auf Datenbank beschränken
   - HTTPS für Web-Version verwenden

2. **Updates**:
   - Regelmäßige Updates der Abhängigkeiten
   - Sicherheitspatches zeitnah einspielen

3. **Monitoring**:
   - Log-Dateien überwachen
   - Performance-Metriken verfolgen

### Wartungsaufgaben

#### Wöchentlich
- Datenbank-Backup erstellen
- Log-Dateien prüfen
- System-Performance überwachen

#### Monatlich
- Abhängigkeiten auf Updates prüfen
- Datenbank-Größe überwachen
- Benutzer-Feedback auswerten

#### Jährlich
- Vollständige System-Überprüfung
- Sicherheitsaudit durchführen
- Backup-Strategie überprüfen

## Troubleshooting

### Häufige Probleme

#### Web-Version startet nicht
```bash
# Abhängigkeiten neu installieren
pip install --upgrade -r requirements.txt

# Port-Konflikt prüfen
netstat -an | grep 8501

# Alternative Port verwenden
streamlit run app.py --server.port 8502
```

#### Desktop-Version startet nicht
```bash
# Python-Version prüfen
python --version

# Abhängigkeiten prüfen
pip list | grep fpdf2
pip list | grep Pillow

# Tkinter-Installation prüfen
python -c "import tkinter; print('Tkinter verfügbar')"
```

#### Datenbank-Probleme
```bash
# Datenbank-Integrität prüfen
sqlite3 glanzwerk_invoicing.db "PRAGMA integrity_check;"

# Datenbank neu erstellen (Vorsicht: Datenverlust!)
rm glanzwerk_invoicing.db
python -c "from shared.database import DatabaseManager; DatabaseManager()"
```

### Log-Dateien

#### Streamlit Logs
```bash
# Streamlit-Logs anzeigen
streamlit run app.py --logger.level debug
```

#### Desktop-Anwendung Logs
```python
# Logging in main.py hinzufügen
import logging

logging.basicConfig(
    filename='glanzwerk.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
```

## Support und Kontakt

Bei Problemen mit Installation oder Deployment:

**E-Mail**: support@glanzwerk-rheinland.de
**Telefon**: +49 171 1858241

**Technische Dokumentation**: Siehe README.md im Repository
**Benutzerhandbuch**: Siehe Benutzerhandbuch.pdf

---

**Version**: 1.0
**Letzte Aktualisierung**: August 2025
**© 2025 Glanzwerk Rheinland - Alle Rechte vorbehalten**

