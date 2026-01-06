# VoetbalStat - Gebruikershandleiding

## Inhoud
1. [Opstarten](#opstarten)
2. [Hoofdscherm](#hoofdscherm)
3. [Speelminuten Tab](#speelminuten-tab)
4. [Speler Details Tab](#speler-details-tab)
5. [Statistieken Tab](#statistieken-tab)
6. [Excel Export](#excel-export)
7. [Excel Import](#excel-import)
8. [Tips en Tricks](#tips-en-tricks)

---

## Opstarten

### Vanuit Python
```bash
python voetbalstat.py
```

### Vanuit .exe bestand
Dubbelklik op `VoetbalStat.exe`

Bij de eerste keer opstarten wordt automatisch een `voetbalstat.db` database bestand aangemaakt.

---

## Hoofdscherm

Het hoofdscherm bestaat uit drie tabs:
- **Speelminuten**: Overzicht van alle spelers en wedstrijden
- **Speler Details**: Gedetailleerde statistieken per speler
- **Statistieken**: Overall overzicht en wedstrijdstatistieken

### Menu Balk

**Bestand**
- **Open Excel...**: Importeer data uit een Excel bestand
- **Exporteer naar Excel...** (Ctrl+E): Exporteer alle data naar Excel
- **Afsluiten** (Ctrl+Q): Sluit de applicatie

---

## Speelminuten Tab

Dit is het hoofdscherm waar je spelers en wedstrijden beheert.

### Speler Toevoegen
1. Klik op de knop **"+ Nieuwe Speler"**
2. Voer de naam van de speler in
3. Klik op **"Toevoegen"**

De speler verschijnt automatisch in de tabel.

### Wedstrijd Toevoegen
1. Klik op de knop **"+ Nieuwe Wedstrijd"**
2. Selecteer de **datum** (standaard is vandaag)
3. Voer optioneel de **tegenstander** in
4. Voer optioneel de **locatie** in
5. Klik op **"Toevoegen"**

De wedstrijd verschijnt als nieuwe kolom in de tabel.

### Speelminuten Invoeren
1. Dubbelklik op een cel in de tabel
2. Typ het aantal gespeelde minuten
3. Druk op Enter

**Tip**: Laat de cel leeg voor 0 minuten.

### Naar Speler Details Gaan
Klik eenmaal op de **naam** van een speler (blauwe onderstreepte tekst) om direct naar hun detailpagina te gaan.

---

## Speler Details Tab

Hier kun je gedetailleerde statistieken per speler bekijken en bewerken.

### Speler Selecteren
Gebruik de dropdown bovenaan om een speler te selecteren.

### Statistieken Invoeren
1. Dubbelklik op een cel onder **Doelpunten**, **Gele Kaarten** of **Rode Kaarten**
2. Typ het aantal
3. Druk op Enter

De totalen worden automatisch bijgewerkt bovenaan.

### Informatie Weergegeven
- **Datum**: Wanneer de wedstrijd gespeeld werd
- **Tegenstander**: Tegen wie gespeeld werd
- **Minuten**: Hoeveel minuten de speler speelde (alleen lezen, bewerk in Speelminuten tab)
- **Doelpunten**: Aantal gescoorde doelpunten
- **Gele Kaarten**: Aantal gele kaarten
- **Rode Kaarten**: Aantal rode kaarten

**Totaal** regel toont de som van alle wedstrijden.

---

## Statistieken Tab

Dit tab toont een overzicht van alle statistieken.

### Overall Statistieken per Speler
Bovenste tabel toont per speler:
- Totaal gespeelde minuten
- Totaal aantal doelpunten
- Totaal aantal gele kaarten
- Totaal aantal rode kaarten

### Statistieken per Wedstrijd
Onderste tabel toont per wedstrijd:
- Datum
- Tegenstander
- Totaal aantal gespeelde minuten (alle spelers samen)
- Totaal aantal doelpunten (team)
- Totaal aantal gele kaarten (team)
- Totaal aantal rode kaarten (team)

---

## Excel Export

### Exporteren
1. Ga naar **Bestand > Exporteer naar Excel** of druk **Ctrl+E**
2. Kies een locatie en bestandsnaam
3. Klik op **Opslaan**

Standaard wordt geëxporteerd naar de `exports/` folder met een timestamp in de bestandsnaam.

### Excel Structuur

Het gegenereerde Excel bestand bevat meerdere sheets:

#### 1. Speelminuten Sheet
- **Eerste kolom**: Spelersnamen (klikbaar - link naar hun sheet)
- **Overige kolommen**: Wedstrijden (datum als kop)
- **Cellen**: Aantal gespeelde minuten

#### 2. Individuele Speler Sheets
Voor elke speler wordt automatisch een sheet aangemaakt met:
- Titel met spelersnaam
- Tabel met per wedstrijd:
  - Datum
  - Tegenstander
  - Minuten
  - Doelpunten
  - Gele Kaarten
  - Rode Kaarten
- **TOTAAL** regel onderaan met sommen

#### 3. Statistieken Overzicht Sheet
- **Bovenste sectie**: Overall statistieken per speler
- **Onderste sectie**: Statistieken per wedstrijd

### Excel Opmaak
- Professionele kleuren en borders
- Headers met duidelijke achtergrondkleuren
- Hyperlinks voor navigatie
- Automatische kolombreedte

---

## Excel Import

### Importeren
1. Ga naar **Bestand > Open Excel...**
2. Selecteer een Excel bestand
3. Klik op **Openen**

### Excel Vereisten

Het Excel bestand moet de volgende structuur hebben:

**Sheet naam**: "Speelminuten"

**Structuur**:
```
         | A               | B         | C         | D         |
---------|-----------------|-----------|-----------|-----------|
    1    | Speler          | 01-01-24  | 08-01-24  | 15-01-24  |
    2    | Jan Jansen      | 90        | 45        | 90        |
    3    | Piet Pietersen  | 60        | 90        | 0         |
```

- **Cel A1**: "Speler"
- **Rij 1 (B1, C1, ...)**: Wedstrijd datums
- **Kolom A (A2, A3, ...)**: Spelersnamen
- **Overige cellen**: Speelminuten (getallen)

**Belangrijk**:
- Nieuwe spelers worden automatisch toegevoegd
- Nieuwe wedstrijden worden automatisch toegevoegd
- Bestaande data wordt overschreven bij conflicten
- Statistieken (doelpunten/kaarten) worden NIET geïmporteerd

---

## Tips en Tricks

### Sneltoetsen
- **Ctrl+E**: Snel exporteren naar Excel
- **Ctrl+Q**: Applicatie afsluiten

### Efficiënt Werken
1. **Eerst alles invoeren**: Voeg eerst alle spelers en wedstrijden toe
2. **Dan minuten**: Vul de speelminuten in op het Speelminuten tab
3. **Tot slot statistieken**: Ga naar Speler Details voor gedetailleerde stats
4. **Regelmatig exporteren**: Maak regelmatig een Excel backup

### Klikbare Namen
De spelersnamen in het Speelminuten tab zijn klikbaar. Dit is de snelste manier om naar een speler te navigeren.

### Lege Cellen
Laat cellen leeg voor 0 waarden. Dit houdt de tabel overzichtelijk.

### Ververs Knop
Als data niet automatisch bijgewerkt wordt, gebruik de **"Ververs"** knop in het Speelminuten tab.

### Database Backup
De database staat in `voetbalstat.db`. Kopieer dit bestand regelmatig voor een backup.

### Excel als Backup
Gebruik de Excel export functie als extra backup van je data.

### Import & Export Cyclus
Je kunt data exporteren, in Excel bewerken, en weer importeren. Let op dat alleen speelminuten worden geïmporteerd, statistieken moeten in de applicatie worden ingevoerd.

---

## Probleemoplossing

### Applicatie start niet
- Controleer of Python correct geïnstalleerd is
- Controleer of alle dependencies geïnstalleerd zijn: `pip install -r requirements.txt`

### Data verdwijnt
- Controleer of `voetbalstat.db` nog steeds in de applicatie folder staat
- Herstel van een Excel backup via Import functie

### Excel export mislukt
- Controleer of de `exports/` folder bestaat
- Controleer of je schrijfrechten hebt in de folder
- Controleer of het Excel bestand niet al geopend is

### Import werkt niet
- Controleer of het Excel bestand de juiste structuur heeft
- Controleer of de sheet "Speelminuten" heet
- Controleer of de eerste rij datums bevat

### Data niet zichtbaar
- Gebruik de "Ververs" knop
- Herstart de applicatie

---

## Contact & Support

Voor vragen of problemen, neem contact op via de projectbeheerder.

**Versie**: 1.0
**Laatste update**: December 2024



