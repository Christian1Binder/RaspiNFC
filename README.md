# RaspiNFC - Zeiterfassungssystem

Ein einfaches Zeiterfassungssystem für KMUs basierend auf Raspberry Pi und NFC (PN532).

## Funktionen

*   **Mitarbeiterverwaltung**: Anlegen und Bearbeiten von Mitarbeitern (Name, Email, NFC-ID).
*   **Vertragsarten**: Unterstützung für 40h und 41h Wochenverträge.
*   **Zeiterfassung**:
    *   Kommen / Gehen
    *   Pausen
    *   Dienstreisen
*   **Abwesenheitsverwaltung**: Verwaltung von Urlaub, Krankheit, Lehrgängen, etc.
*   **Terminal-Simulation**: Web-Oberfläche zur Simulation des Hardware-Terminals (für Tests ohne Hardware).
*   **Dashboard**: Übersicht für die Verwaltung.

## Installation & Setup

1.  **Voraussetzungen**: Python 3.8 oder höher.
2.  **Abhängigkeiten installieren**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Datenbank initialisieren**:
    ```bash
    python init_db.py
    ```
4.  **Server starten**:
    ```bash
    python run.py
    ```
    Der Server läuft nun auf `http://localhost:5000`.

## Nutzung

### Terminal (Simulation)
Unter `http://localhost:5000/` befindet sich das Terminal.
1.  Wähle eine Aktion (z.B. KOMMEN).
2.  Gib eine NFC-ID ein (oder scanne sie, falls ein Scanner als Tastatur angeschlossen ist).
    *   Zum Testen kannst du einem Mitarbeiter im Admin-Bereich eine NFC-ID geben (z.B. "TEST-CHIP") und diese hier eingeben.

### Admin Dashboard
Unter `http://localhost:5000/dashboard` befindet sich die Verwaltung.
*   Hier können Mitarbeiter angelegt und bearbeitet werden.
*   Zeiteinträge können eingesehen werden.
*   Urlaub und andere Abwesenheiten können eingetragen werden.

## Hardware-Integration (Ausblick)

Um den echten PN532 Reader zu verwenden:
1.  Verbinde den PN532 mit dem Raspberry Pi (SPI/I2C/UART).
2.  Installiere nötige Bibliotheken (z.B. `nfcpy` oder `adafruit-circuitpython-pn532`).
3.  Implementiere die `PN532Reader`-Klasse in `app/nfc_reader.py`.
4.  Erstelle ein Skript, das in einer Endlosschleife auf NFC-Tags wartet und `TimeTrackingService.handle_scan` aufruft.
