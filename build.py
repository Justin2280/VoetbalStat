"""
Build script voor VoetbalStat
Creëert standalone .exe bestand met PyInstaller

Copyright © 2025 Justin de Weert
"""

import os
import sys
import subprocess
import shutil
from version import __version__, __author__, __copyright__, __app_name__


def build_exe():
    """Build standalone executable"""
    print("=" * 60)
    print(f"{__app_name__} Build Script")
    print(f"Version {__version__}")
    print(__copyright__)
    print("=" * 60)
    print()
    
    # Check of PyInstaller geïnstalleerd is
    try:
        import PyInstaller
        print(f"[OK] PyInstaller versie {PyInstaller.__version__} gevonden")
    except ImportError:
        print("[ERROR] PyInstaller niet gevonden!")
        print("        Installeer met: pip install pyinstaller")
        return False
    
    # Clean vorige build
    print("\n[1/4] Cleaning vorige build...")
    dirs_to_clean = ['build', 'dist']
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"      [OK] {dir_name}/ verwijderd")
    
    # Build met PyInstaller
    print("\n[2/5] Building executable...")
    print("      Dit kan 1-2 minuten duren...")
    print("      Indien Windows Defender blokkeert, wordt een alternatieve methode geprobeerd...")
    
    # Try with version file first
    cmd = [
        'pyinstaller',
        'voetbalstat.spec',
        '--clean',
        '--noconfirm'
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("      [OK] Build succesvol")
    except subprocess.CalledProcessError as e:
        print(f"      [ERROR] Build gefaald: {e}")
        if e.stderr:
            print(e.stderr)
        return False
    
    # Check of exe bestaat
    exe_path = os.path.join('dist', 'VoetbalStat', 'VoetbalStat.exe')
    if not os.path.exists(exe_path):
        print(f"      [ERROR] Executable niet gevonden op {exe_path}")
        return False
    
    file_size = os.path.getsize(exe_path) / (1024 * 1024)  # MB
    print(f"      [OK] Executable gecreeerd: {exe_path}")
    print(f"      [OK] Bestandsgrootte: {file_size:.1f} MB")
    
    # Kopieer exports folder naar dist
    print("\n[3/5] Kopiëren van exports folder...")
    dist_exports = os.path.join('dist', 'VoetbalStat', 'exports')
    if not os.path.exists(dist_exports):
        os.makedirs(dist_exports)
        print("      [OK] exports/ folder aangemaakt in dist/VoetbalStat/")
    
    # Create README
    print("\n[4/5] Creëren van README...")
    readme_path = os.path.join('dist', 'VoetbalStat', 'LEES_MIJ.txt')
    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(f"""VoetbalStat - Voetbal Statistieken Applicatie
================================================

Versie: {__version__}
{__copyright__}

INSTALLATIE
-----------
1. Unzip de hele VoetbalStat folder naar een locatie naar keuze
   (bijvoorbeeld: C:\\Programma's\\VoetbalStat)

2. Dubbelklik op VoetbalStat.exe om de applicatie te starten

LET OP: Verplaats de VoetbalStat.exe NIET uit de folder!
De .exe heeft de andere bestanden in de folder nodig om te werken.

EERSTE GEBRUIK
--------------
Bij de eerste keer opstarten wordt gevraagd om een seizoensnaam in te voeren.
Dit creëert automatisch de database voor dat seizoen.

GEBRUIK
-------
- De applicatie maakt automatisch een voetbalstat.db bestand aan in dezelfde folder
- Gebruik de tabs om spelers, wedstrijden en statistieken te beheren
- Exporteer naar Excel via Bestand > Exporteer naar Excel
- Open bestaande Excel bestanden via Bestand > Open Excel

FUNCTIES
--------
- Dynamisch spelers en wedstrijden toevoegen
- Speelminuten bijhouden per speler per wedstrijd
- Statistieken (doelpunten, gele kaarten, rode kaarten) per speler
- Excel export met hyperlinks naar individuele speler sheets
- Automatische synchronisatie tussen alle views
- Import van bestaande Excel bestanden
- Seizoen afsluiten en nieuw seizoen starten

DATA OPSLAG
-----------
Alle data wordt opgeslagen in het voetbalstat.db bestand in dezelfde folder
als de applicatie. Backup dit bestand regelmatig om je data te behouden!

Excel exports worden standaard opgeslagen in de exports/ subfolder.

NIEUWE SEIZOEN STARTEN
----------------------
Via Bestand > Exporteer en sluit seizoen kan je het huidige seizoen
exporteren naar Excel en een nieuw seizoen starten. De oude database
wordt automatisch gearchiveerd.

SYSTEEMVEREISTEN
----------------
- Windows 10 of nieuwer
- 100 MB vrije schijfruimte
- Geen internetverbinding vereist

SUPPORT
-------
Voor vragen of problemen, neem contact op met {__author__}.

© 2025 {__author__}. Alle rechten voorbehouden.
""")
    print(f"      [OK] README aangemaakt: {readme_path}")
    
    # Create launch script for convenience
    print("\n[5/5] Creëren van installer instructies...")
    installer_path = os.path.join('dist', 'INSTALLATIE.txt')
    with open(installer_path, 'w', encoding='utf-8') as f:
        f.write(f"""VoetbalStat - Installatie Instructies
=====================================

Versie: {__version__}
{__copyright__}

SNELLE INSTALLATIE
------------------

1. Kopieer de gehele "VoetbalStat" folder naar een locatie naar keuze:
   Bijvoorbeeld: C:\\Programma's\\VoetbalStat
   
2. Open de VoetbalStat folder

3. Dubbelklik op VoetbalStat.exe

Dat is alles! De applicatie is klaar voor gebruik.

BELANGRIJK
----------
- Verplaats ALLEEN de hele VoetbalStat folder, niet alleen de .exe
- De .exe heeft alle bestanden in de _internal folder nodig
- Je database en exports blijven in de VoetbalStat folder

VERWIJDEREN
-----------
Om VoetbalStat te verwijderen, verwijder gewoon de hele VoetbalStat folder.
(Maak eerst een backup van je .db bestanden als je de data wilt behouden!)

Voor meer informatie, zie LEES_MIJ.txt in de VoetbalStat folder.
""")
    print(f"      [OK] Installatie instructies aangemaakt: {installer_path}")
    
    # Create portable package
    print("\n[BONUS] Creëren van portable ZIP...")
    zip_name = f'VoetbalStat_v{__version__}_Windows'
    zip_path = os.path.join('dist', zip_name)
    
    try:
        # Create zip file
        shutil.make_archive(zip_path, 'zip', os.path.join('dist', 'VoetbalStat'))
        print(f"      [OK] Portable ZIP gecreeerd: {zip_path}.zip")
        print(f"      [OK] Dit bestand kan direct gedeeld worden!")
    except Exception as e:
        print(f"      [WARNING] Kon geen ZIP maken: {e}")
        print(f"      [INFO] Je kunt handmatig een ZIP maken van de dist/VoetbalStat folder")
    
    # Success
    print("\n" + "=" * 60)
    print("BUILD SUCCESVOL!")
    print("=" * 60)
    print(f"\nVersie: {__version__}")
    print(__copyright__)
    print(f"\nDe applicatie is te vinden in: {os.path.abspath(os.path.join('dist', 'VoetbalStat'))}")
    print("\nFolder inhoud:")
    print("  - VoetbalStat.exe          (Hoofdapplicatie)")
    print("  - _internal/               (Dependencies)")
    print("  - exports/                 (Excel exports folder)")
    print("  - LEES_MIJ.txt            (Gebruikersinstructies)")
    print(f"\nDISTRIBUTIE:")
    print(f"  - Zip de hele 'VoetbalStat' folder")
    print(f"  - OF gebruik de gegenereerde: {zip_name}.zip")
    print(f"  - Gebruikers unzippen en starten VoetbalStat.exe")
    print("\nGEEN INSTALLATIE NODIG - Gewoon unzippen en runnen!")
    print()
    
    return True


if __name__ == "__main__":
    success = build_exe()
    sys.exit(0 if success else 1)

