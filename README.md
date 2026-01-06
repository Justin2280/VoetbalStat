# VoetbalStat

Een desktop applicatie voor het bijhouden van voetbal statistieken met Excel export functionaliteit.

**Versie:** 1.0.0  
**Auteur:** Justin de Weert  
**Copyright:** © 2025 Justin de Weert. Alle rechten voorbehouden.

## Features

- ✅ Dynamisch spelers en wedstrijden toevoegen
- ✅ Speelminuten bijhouden per speler per wedstrijd
- ✅ Statistieken (doelpunten, gele kaarten, rode kaarten) per speler
- ✅ Excel export met professionele formatting
- ✅ Hyperlinks in Excel naar individuele speler sheets
- ✅ Automatische synchronisatie tussen alle views
- ✅ Import van bestaande Excel bestanden
- ✅ SQLite database voor data persistentie
- ✅ Standalone .exe exporteerbaar

## Installatie

### Vereisten

- Python 3.8+
- pip

### Setup

1. Clone de repository of download de bestanden
2. Installeer dependencies:

```bash
pip install -r requirements.txt
```

## Gebruik

### Applicatie starten

```bash
python voetbalstat.py
```

### Applicatie builden naar .exe

**Aanbevolen methode (vermijdt Windows Defender problemen):**

```bash
.\build_simple.bat
```

De standalone applicatie wordt aangemaakt in de `dist/VoetbalStat/` folder.

**Belangrijke informatie over de build:**
- Bouwt in `C:\Temp` om Windows Defender blokkering te vermijden
- De build gebruikt `--onedir` voor betere compatibiliteit en snellere startup
- Windows versie informatie (copyright, versie) wordt automatisch toegevoegd
- Een portable ZIP wordt automatisch aangemaakt voor gemakkelijke distributie
- De .exe kan direct gedeeld worden - geen installatie nodig!

**Distributie:**
1. De build creëert een `VoetbalStat_v1.0.0_Windows.zip` in de `dist/` folder (282 MB)
2. Gebruikers kunnen deze ZIP unzippen en direct `VoetbalStat.exe` starten
3. Geen installatie vereist - gewoon unzippen en runnen!

**Troubleshooting:**
- Zie `SNELLE_BUILD_GIDS.md` voor quick reference
- Zie `BUILD_INSTRUCTIES.md` voor volledige documentatie
- Windows Defender kan bouwen blokkeren - gebruik `build_simple.bat`

## Applicatie Structuur

```
voetbal_stat/
├── voetbalstat.py          # Main entry point
├── main_window.py          # GUI main window met tabs
├── database.py             # SQLite database logica
├── excel_handler.py        # Excel import/export
├── dialogs.py              # Input dialogs
├── requirements.txt        # Python dependencies
├── build.py                # Build script voor .exe
├── voetbalstat.spec        # PyInstaller configuratie
├── voetbalstat.db          # SQLite database (runtime)
└── exports/                # Excel exports folder
```

## Gebruik van de Applicatie

### 1. Speelminuten Tab

- Voeg spelers toe met de "+ Nieuwe Speler" knop
- Voeg wedstrijden toe met de "+ Nieuwe Wedstrijd" knop
- Klik op een speler naam om naar hun detail pagina te gaan
- Dubbelklik op minuten cellen om speeltijd in te voeren

### 2. Speler Details Tab

- Selecteer een speler uit de dropdown
- Bekijk en bewerk statistieken per wedstrijd
- Voer doelpunten, gele kaarten en rode kaarten in
- Zie totalen bovenaan

### 3. Statistieken Tab

- Bekijk overall statistieken per speler
- Bekijk statistieken per wedstrijd
- Alle data automatisch berekend

### Excel Export

**Bestand > Exporteer naar Excel**

Het Excel bestand bevat:
- **Speelminuten sheet**: Grid met alle spelers en wedstrijden
  - Speler namen zijn klikbaar en linken naar hun individuele sheet
- **Individuele speler sheets**: Automatisch gegenereerd per speler
  - Alle statistieken per wedstrijd
  - Totalen onderaan
- **Statistieken Overzicht sheet**:
  - Overall stats per speler
  - Stats per wedstrijd

### Excel Import

**Bestand > Open Excel**

Import een bestaand Excel bestand met de juiste structuur:
- Eerste sheet moet "Speelminuten" heten
- Eerste rij: datums van wedstrijden (vanaf kolom B)
- Eerste kolom: namen van spelers (vanaf rij 2)
- Cellen: speelminuten

## Database Schema

### Tabellen

1. **spelers**: id, naam, actief
2. **wedstrijden**: id, datum, tegenstander, locatie
3. **speelminuten**: speler_id, wedstrijd_id, minuten
4. **statistieken**: speler_id, wedstrijd_id, doelpunten, gele_kaarten, rode_kaarten

## Technologie Stack

- **GUI**: PyQt5
- **Database**: SQLite3
- **Excel**: openpyxl
- **Packaging**: PyInstaller

## Versiegeschiedenis

### Versie 1.0.0 (December 2025)
- Initële release
- Alle basis functionaliteit geïmplementeerd
- Windows executable met volledige metadata
- Copyright en versie informatie toegevoegd
- About dialog toegevoegd

## Licentie

Copyright © 2025 Justin de Weert. Alle rechten voorbehouden.

Deze software is eigendom van Justin de Weert en mag niet worden gekopieerd, 
gedistribueerd of aangepast zonder uitdrukkelijke schriftelijke toestemming.


