# VoetbalStat - Installatie Instructies

## Optie 1: Vanuit Python (Development)

### Vereisten
- Python 3.8 of hoger
- pip (Python package manager)

### Stappen

1. **Download of clone de repository**
   ```bash
   git clone <repository-url>
   cd voetbal_stat
   ```

2. **Installeer dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start de applicatie**
   ```bash
   python voetbalstat.py
   ```

---

## Optie 2: Standalone .exe (End Users)

### Build de .exe

1. **Zorg dat alle dependencies geïnstalleerd zijn**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run het build script**
   ```bash
   python build.py
   ```

   Dit proces kan 1-2 minuten duren. PyInstaller zal:
   - Een `build/` folder aanmaken (tijdelijk)
   - Een `dist/` folder aanmaken met de output

3. **Vind de applicatie**
   De standalone applicatie is te vinden in `dist/`:
   - `VoetbalStat.exe` - De uitvoerbare applicatie
   - `exports/` - Folder voor Excel exports (leeg)
   - `README.txt` - Gebruikersinstructies

### Distributie

**Om de applicatie te distribueren:**

1. Kopieer de volgende bestanden/folders uit `dist/`:
   - `VoetbalStat.exe`
   - `exports/` folder
   - `README.txt` (optioneel)

2. Plaats deze in een folder (bijv. `VoetbalStat/`)

3. Zip de folder of deel direct

4. **Gebruikers kunnen dan:**
   - De folder uitpakken
   - Dubbelklikken op `VoetbalStat.exe`
   - De applicatie start zonder verdere installatie!

---

## Bestandsgrootte

De standalone .exe is ongeveer **25-35 MB** groot (inclusief PyQt5 en dependencies).

---

## Systeem Vereisten

### Voor Python versie:
- Windows 7/10/11, macOS 10.13+, of Linux
- Python 3.8+
- 50 MB vrije schijfruimte

### Voor .exe versie:
- Windows 7/10/11 (64-bit)
- Geen Python installatie nodig
- 50 MB vrije schijfruimte

---

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### PyInstaller build fails
Zorg dat je de laatste versie hebt:
```bash
pip install --upgrade pyinstaller
```

### .exe start niet
- Controleer of Windows Defender de app niet blokkeert
- Run als Administrator
- Controleer of de `exports/` folder in dezelfde map staat

### Database errors
De database (`voetbalstat.db`) wordt automatisch aangemaakt in dezelfde folder als de .exe of .py file.

---

## Ontwikkeling

### Project Structuur
```
voetbal_stat/
├── voetbalstat.py          # Main entry point
├── main_window.py          # GUI main window
├── database.py             # Database logica
├── excel_handler.py        # Excel import/export
├── dialogs.py              # UI dialogs
├── requirements.txt        # Dependencies
├── build.py                # Build script
├── voetbalstat.spec        # PyInstaller config
├── test_voetbalstat.py     # Test script
├── README.md               # Project README
├── GEBRUIKERSHANDLEIDING.md # User manual
└── INSTALLATIE.md          # Dit bestand
```

### Tests Uitvoeren
```bash
python test_voetbalstat.py
```

Dit test:
- Database CRUD operaties
- Excel export/import
- Data integriteit
- Grid functionaliteit

---

## Dependencies

Zie `requirements.txt` voor volledige lijst:
- **PyQt5** (5.15.10) - GUI framework
- **openpyxl** (3.1.2) - Excel operaties
- **pyinstaller** (6.3.0) - .exe packaging

---

## Updates

### Update Python versie
```bash
git pull  # of download nieuwe versie
pip install -r requirements.txt --upgrade
python voetbalstat.py
```

### Update .exe versie
1. Download nieuwe release
2. Vervang oude `VoetbalStat.exe`
3. Bewaar je `voetbalstat.db` database!

---

## Database Migratie

Als je van Python naar .exe wilt (of andersom):

1. **Exporteer data naar Excel**
   - Open oude versie
   - Bestand > Exporteer naar Excel

2. **Start nieuwe versie**
   - Open nieuwe versie
   - Bestand > Open Excel
   - Selecteer geëxporteerde bestand

3. **Verifieer data**
   - Controleer of alle data correct is geïmporteerd
   - Voer statistieken opnieuw in (deze worden niet geïmporteerd)

---

## Support

Voor vragen of problemen:
- Check de GEBRUIKERSHANDLEIDING.md
- Test met test_voetbalstat.py
- Neem contact op met de ontwikkelaar

**Versie**: 1.0
**Laatste update**: December 2024



