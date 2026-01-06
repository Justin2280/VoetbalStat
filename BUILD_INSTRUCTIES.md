# VoetbalStat - Build Instructies

## ⚠️ BELANGRIJK: Windows Defender Problemen

Windows Defender kan PyInstaller AGRESSIEF blokkeren tijdens het builden, zelfs in Admin mode!
Dit komt doordat Windows Defender nieuwe .exe bestanden in real-time scant en blokkeert.

## ✅ WERKENDE OPLOSSING: Gebruik build_simple.bat

**Aanbevolen methode** - Bouwt in C:\Temp om folder-specifieke beveiliging te vermijden:

```bash
.\build_simple.bat
```

Dit script:
1. Kopieert bestanden naar `C:\Temp\voetbal_build`
2. Bouwt daar de executable (vermijdt GitHub folder beveiliging)
3. Kopieert het resultaat terug naar `dist\VoetbalStat`
4. Creëert automatisch een portable ZIP

**Resultaat**: `dist\VoetbalStat_v1.0.0_Windows.zip` - Klaar voor distributie!

## Alternatieve Oplossingen (als build_simple.bat niet werkt)

### Optie 1: Windows Defender Tijdelijk Uitschakelen (Admin Required)

**Let op**: Schakel Windows Defender weer IN na het builden!

```powershell
# Uitschakelen (in Admin PowerShell/CMD)
Set-MpPreference -DisableRealtimeMonitoring $true

# Build
python build.py

# Direct weer inschakelen!
Set-MpPreference -DisableRealtimeMonitoring $false
```

### Optie 2: Windows Defender Uitzonderingen Toevoegen (Admin Required)

```powershell
# Voeg uitzonderingen toe (in Admin PowerShell)
Add-MpPreference -ExclusionPath "C:\Users\<USERNAME>\Documents\GitHub\voetbal_stat"
Add-MpPreference -ExclusionPath "C:\Temp"
```

**Vervolgens**:
```bash
python build.py
```

### Optie 3: Handmatige Build naar Andere Locatie

Als je volledig handmatig wilt builden:

```bash
# Bouw naar C:\Temp
pyinstaller --noconfirm --distpath "C:\Temp\dist" --workpath "C:\Temp\work" voetbalstat.spec

# Kopieer terug
xcopy /E /I /Y "C:\Temp\dist\VoetbalStat" "dist\VoetbalStat\"
```

### Optie 4: Development Mode (Geen Build)

Voor development kun je direct vanuit Python runnen:

```bash
pip install -r requirements.txt
python voetbalstat.py
```

Of gebruik het **run.bat** bestand:
```bash
run.bat
```

## 📋 Aanbevolen Workflow

### Voor Development:
```bash
python voetbalstat.py
```

### Voor Distributie (VOLLEDIGE STAPPEN):

```bash
# 1. Start Cursor/Terminal in ADMIN MODE

# 2. Navigeer naar project folder
cd C:\Users\<USERNAME>\Documents\GitHub\voetbal_stat

# 3. Run de build script (bouwt in C:\Temp)
.\build_simple.bat

# 4. Resultaat:
#    - dist\VoetbalStat\ (folder met exe)
#    - dist\VoetbalStat_v1.0.0_Windows.zip (ready to share!)

# 5. Test de exe
cd dist\VoetbalStat
.\VoetbalStat.exe
```

**Output**: `dist\VoetbalStat_v1.0.0_Windows.zip` - Direct te distribueren!

## ✅ Verificatie na Build

Als de build succesvol was, controleer:

```
dist\VoetbalStat\
├── VoetbalStat.exe          # Main executable (~6 MB)
├── _internal\               # Dependencies folder (~300 files)
├── exports\                 # Excel exports folder
└── LEES_MIJ.txt            # Gebruikersinstructies

dist\VoetbalStat_v1.0.0_Windows.zip  # Ready voor distributie (~282 MB)
```

### Test de Executable:
```bash
cd dist\VoetbalStat
.\VoetbalStat.exe
```

De applicatie moet:
- ✅ Starten zonder errors
- ✅ Vragen om seizoensnaam (eerste keer)
- ✅ Tonen: "VoetbalStat v1.0.0" in window title
- ✅ Copyright in statusbar tonen
- ✅ About dialog beschikbaar (Help > Over VoetbalStat)

## Alternatief: Portable Python

Een andere optie is om een portable Python distributie te maken:

1. Download WinPython (portable Python voor Windows)
2. Installeer de app dependencies
3. Creëer een launcher script
4. Distributeer de hele Python environment

Dit is groter maar garanteert dat alles werkt.

## Quick Start Script

Gebruik `run.bat` voor ontwikkeling:

```batch
@echo off
python voetbalstat.py
```

## 🐛 Troubleshooting

### "Permission Denied" tijdens build
**Oorzaak**: Windows Defender blokkeert PyInstaller in real-time

**Oplossing**: 
1. Gebruik `build_simple.bat` (bouwt in C:\Temp)
2. OF: Run in Admin mode + tijdelijk Defender uitschakelen
3. OF: Voeg folder uitzonderingen toe

### "Module not found" na build
**Oplossing**: Voeg missing modules toe aan `voetbalstat.spec` onder `hiddenimports`

### .exe start niet / Crashed onmiddellijk
**Oplossing**: 
1. Run vanuit command line om errors te zien:
   ```bash
   cd dist\VoetbalStat
   .\VoetbalStat.exe
   ```
2. Check Windows Event Viewer voor crashes
3. Controleer of _internal folder aanwezig is

### "VCRUNTIME140.dll not found"
**Oorzaak**: Missende Visual C++ Redistributable (zeldzaam met onedir build)

**Oplossing**: Install Microsoft Visual C++ Redistributable
- Meestal al aanwezig op moderne Windows systemen
- Download van Microsoft website indien nodig

### Virus/Malware warning bij gebruikers
**Oorzaak**: Nieuwe .exe zonder digitale handtekening

**Oplossing voor gebruikers**:
1. Klik "More info" / "Meer info"
2. Klik "Run anyway" / "Toch uitvoeren"

**Voor ontwikkelaar** (optioneel, kost geld):
- Koop code signing certificate (~€200-500/jaar)
- Sign de .exe met signtool.exe

### Build is EXTREEM traag (>10 minuten)
**Oorzaak**: Windows Defender / Antivirus scant elk bestand

**Oplossing**:
1. Voeg C:\Temp en project folder toe aan Defender exclusions
2. Gebruik build_simple.bat
3. Overweeg build op een andere machine

## 📝 Extra Tips

### Versie Nummer Updaten
1. Edit `version.py`:
   ```python
   __version__ = "1.1.0"  # Update hier
   ```
2. Edit `version_info.txt` (Windows metadata):
   ```
   filevers=(1, 1, 0, 0),  # Update hier
   prodvers=(1, 1, 0, 0),  # En hier
   ```
3. Run `build_simple.bat`

### Build Grootte Verkleinen
De build is ~282 MB vanwege numpy/mkl libraries voor openpyxl.
Dit is normaal en noodzakelijk voor Excel functionaliteit.

### Alternatief: Python Distributie
Als builds onmogelijk blijven, distribueer als Python app:
```bash
pip install -r requirements.txt
python voetbalstat.py
```
Maar dit is MINDER gebruiksvriendelijk voor eindgebruikers.



