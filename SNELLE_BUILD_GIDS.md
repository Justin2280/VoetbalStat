# VoetbalStat - Snelle Build Gids 🚀

## ⚡ TL;DR - Snel Builden

```bash
# 1. Open terminal in ADMIN mode
# 2. Navigeer naar project
cd C:\Users\<USERNAME>\Documents\GitHub\voetbal_stat

# 3. Run build script
.\build_simple.bat

# 4. Klaar! 
# Output: dist\VoetbalStat_v1.0.0_Windows.zip
```

## 🎯 Wat Doet build_simple.bat?

1. **Kopieert** source files naar `C:\Temp\voetbal_build`
2. **Bouwt** executable in `C:\Temp` (vermijdt Windows Defender blokkering)
3. **Kopieert** resultaat terug naar `dist\VoetbalStat`
4. **Creëert** automatisch `VoetbalStat_v1.0.0_Windows.zip`

## ⚠️ Waarom Niet Gewoon build.py?

**Probleem**: Windows Defender blokkeert PyInstaller AGRESSIEF in:
- GitHub folders
- Documents folders
- Folders met Git repositories

**Oplossing**: Bouwen in `C:\Temp` vermijdt deze beveiliging.

## 📋 Resultaat na Build

```
dist/
├── VoetbalStat/
│   ├── VoetbalStat.exe (6.3 MB)
│   ├── _internal/ (~300 files)
│   ├── exports/
│   └── LEES_MIJ.txt
└── VoetbalStat_v1.0.0_Windows.zip (282 MB) ⭐ DEEL DIT!
```

## 🔧 Als build_simple.bat NIET Werkt

### Plan B: Tijdelijk Windows Defender Uitschakelen

```powershell
# In ADMIN PowerShell:
Set-MpPreference -DisableRealtimeMonitoring $true
.\build_simple.bat
Set-MpPreference -DisableRealtimeMonitoring $false
```

### Plan C: Defender Uitzonderingen Toevoegen

```powershell
# In ADMIN PowerShell:
Add-MpPreference -ExclusionPath "C:\Users\<USERNAME>\Documents\GitHub\voetbal_stat"
Add-MpPreference -ExclusionPath "C:\Temp"
.\build_simple.bat
```

## 📝 Nieuwe Versie Maken

1. **Update versienummer** in `version.py`:
   ```python
   __version__ = "1.1.0"
   ```

2. **Update Windows metadata** in `version_info.txt`:
   ```
   filevers=(1, 1, 0, 0),
   prodvers=(1, 1, 0, 0),
   ```

3. **Build opnieuw**:
   ```bash
   .\build_simple.bat
   ```

4. **Nieuwe ZIP** is klaar: `VoetbalStat_v1.1.0_Windows.zip`

## ✅ Verificatie Checklist

Na succesvolle build:

- [ ] `dist\VoetbalStat\VoetbalStat.exe` bestaat (~6 MB)
- [ ] `dist\VoetbalStat\_internal\` folder bestaat (~300 files)
- [ ] `dist\VoetbalStat\exports\` folder bestaat
- [ ] `dist\VoetbalStat_v1.0.0_Windows.zip` bestaat (~282 MB)

Test de exe:
```bash
cd dist\VoetbalStat
.\VoetbalStat.exe
```

Verwacht:
- ✅ App start zonder errors
- ✅ Window title: "VoetbalStat v1.0.0"
- ✅ Statusbar toont copyright
- ✅ Help > Over VoetbalStat werkt

## 🐛 Veelvoorkomende Problemen

| Probleem | Oplossing |
|----------|-----------|
| "Permission Denied" | Gebruik `build_simple.bat` in Admin mode |
| Build duurt >10 min | Voeg C:\Temp toe aan Defender exclusions |
| "Module not found" | Check `voetbalstat.spec` hiddenimports |
| .exe start niet | Run in cmd om errors te zien |

## 📚 Meer Info

Zie `BUILD_INSTRUCTIES.md` voor volledige documentatie.

---

**Copyright © 2025 Justin de Weert**

