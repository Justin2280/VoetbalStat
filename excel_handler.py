"""
Excel Handler voor VoetbalStat applicatie
Import en export van Excel bestanden met dynamische sheets
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime
from typing import Optional
import os


class ExcelHandler:
    def __init__(self, database):
        """Initialiseer Excel handler met database referentie"""
        self.db = database
    
    def export_to_excel(self, filepath: str) -> bool:
        """
        Exporteer volledige database naar Excel bestand
        Returns: True als succesvol
        """
        try:
            wb = openpyxl.Workbook()
            
            # Verwijder default sheet
            if 'Sheet' in wb.sheetnames:
                del wb['Sheet']
            
            # 1. Maak Speelminuten sheet
            self._create_speelminuten_sheet(wb)
            
            # 2. Maak individuele speler sheets
            spelers = self.db.get_all_spelers()
            for speler in spelers:
                self._create_speler_sheet(wb, speler)
            
            # 3. Maak Statistieken sheet
            self._create_statistieken_sheet(wb)
            
            # Sla op
            wb.save(filepath)
            return True
        except Exception as e:
            print(f"Error exporting to Excel: {e}")
            return False
    
    def _create_speelminuten_sheet(self, wb):
        """Creëer Speelminuten overview sheet"""
        ws = wb.create_sheet("Speelminuten", 0)
        
        # Haal data op
        spelers, wedstrijden, minuten_dict = self.db.get_speelminuten_grid()
        
        # Styling
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Headers
        ws['A1'] = "Speler"
        ws['A1'].fill = header_fill
        ws['A1'].font = header_font
        ws['A1'].border = border
        ws['A1'].alignment = Alignment(horizontal='left', vertical='center')
        
        # Wedstrijd headers
        for col_idx, wedstrijd in enumerate(wedstrijden, start=2):
            cell = ws.cell(row=1, column=col_idx)
            cell.value = wedstrijd['datum']
            cell.fill = header_fill
            cell.font = header_font
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Speler data
        for row_idx, speler in enumerate(spelers, start=2):
            # Speler naam (met hyperlink naar speler sheet)
            cell = ws.cell(row=row_idx, column=1)
            cell.value = speler['naam']
            cell.hyperlink = f"#{speler['naam']}!A1"
            cell.font = Font(color="0000FF", underline="single")
            cell.border = border
            
            # Speelminuten per wedstrijd
            for col_idx, wedstrijd in enumerate(wedstrijden, start=2):
                cell = ws.cell(row=row_idx, column=col_idx)
                minuten = minuten_dict.get(speler['id'], {}).get(wedstrijd['id'], 0)
                cell.value = minuten if minuten > 0 else ""
                cell.border = border
                cell.alignment = Alignment(horizontal='center')
        
        # Kolom breedtes
        ws.column_dimensions['A'].width = 20
        for col_idx in range(2, len(wedstrijden) + 2):
            ws.column_dimensions[get_column_letter(col_idx)].width = 12
    
    def _create_speler_sheet(self, wb, speler: dict):
        """Creëer individuele speler sheet met statistieken"""
        ws = wb.create_sheet(speler['naam'])
        
        # Styling
        title_font = Font(bold=True, size=14, color="2F5496")
        header_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        header_font = Font(bold=True, size=11)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Titel
        ws['A1'] = f"Statistieken: {speler['naam']}"
        ws['A1'].font = title_font
        ws.merge_cells('A1:F1')
        
        # Headers
        headers = ['Datum', 'Tegenstander', 'Minuten', 'Doelpunten', 'Gele Kaarten', 'Rode Kaarten']
        for col_idx, header in enumerate(headers, start=1):
            cell = ws.cell(row=3, column=col_idx)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Data ophalen
        wedstrijden = self.db.get_all_wedstrijden()
        
        row_idx = 4
        totaal_minuten = 0
        totaal_doelpunten = 0
        totaal_gele = 0
        totaal_rode = 0
        
        for wedstrijd in wedstrijden:
            minuten = self.db.get_speelminuten(speler['id'], wedstrijd['id'])
            stats = self.db.get_statistieken(speler['id'], wedstrijd['id'])
            
            # Datum
            cell = ws.cell(row=row_idx, column=1)
            cell.value = wedstrijd['datum']
            cell.border = border
            
            # Tegenstander
            cell = ws.cell(row=row_idx, column=2)
            cell.value = wedstrijd.get('tegenstander', '')
            cell.border = border
            
            # Minuten
            cell = ws.cell(row=row_idx, column=3)
            cell.value = minuten if minuten > 0 else ""
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            totaal_minuten += minuten
            
            # Doelpunten
            cell = ws.cell(row=row_idx, column=4)
            cell.value = stats.get('doelpunten', 0) if stats.get('doelpunten', 0) > 0 else ""
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            totaal_doelpunten += stats.get('doelpunten', 0)
            
            # Gele kaarten
            cell = ws.cell(row=row_idx, column=5)
            cell.value = stats.get('gele_kaarten', 0) if stats.get('gele_kaarten', 0) > 0 else ""
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            totaal_gele += stats.get('gele_kaarten', 0)
            
            # Rode kaarten
            cell = ws.cell(row=row_idx, column=6)
            cell.value = stats.get('rode_kaarten', 0) if stats.get('rode_kaarten', 0) > 0 else ""
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            totaal_rode += stats.get('rode_kaarten', 0)
            
            row_idx += 1
        
        # Totalen rij
        row_idx += 1
        ws.cell(row=row_idx, column=1).value = "TOTAAL"
        ws.cell(row=row_idx, column=1).font = Font(bold=True)
        
        ws.cell(row=row_idx, column=3).value = totaal_minuten
        ws.cell(row=row_idx, column=3).font = Font(bold=True)
        ws.cell(row=row_idx, column=3).alignment = Alignment(horizontal='center')
        
        ws.cell(row=row_idx, column=4).value = totaal_doelpunten
        ws.cell(row=row_idx, column=4).font = Font(bold=True)
        ws.cell(row=row_idx, column=4).alignment = Alignment(horizontal='center')
        
        ws.cell(row=row_idx, column=5).value = totaal_gele
        ws.cell(row=row_idx, column=5).font = Font(bold=True)
        ws.cell(row=row_idx, column=5).alignment = Alignment(horizontal='center')
        
        ws.cell(row=row_idx, column=6).value = totaal_rode
        ws.cell(row=row_idx, column=6).font = Font(bold=True)
        ws.cell(row=row_idx, column=6).alignment = Alignment(horizontal='center')
        
        # Kolom breedtes
        ws.column_dimensions['A'].width = 12
        ws.column_dimensions['B'].width = 18
        ws.column_dimensions['C'].width = 10
        ws.column_dimensions['D'].width = 12
        ws.column_dimensions['E'].width = 14
        ws.column_dimensions['F'].width = 14
    
    def _create_statistieken_sheet(self, wb):
        """Creëer overall statistieken sheet"""
        ws = wb.create_sheet("Statistieken Overzicht")
        
        # Styling
        title_font = Font(bold=True, size=14, color="2F5496")
        header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
        header_font = Font(bold=True, size=11, color="FFFFFF")
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        # Titel
        ws['A1'] = "Overall Statistieken"
        ws['A1'].font = title_font
        ws.merge_cells('A1:E1')
        
        # Headers
        headers = ['Speler', 'Totaal Minuten', 'Doelpunten', 'Gele Kaarten', 'Rode Kaarten']
        for col_idx, header in enumerate(headers, start=1):
            cell = ws.cell(row=3, column=col_idx)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Data per speler
        spelers = self.db.get_all_spelers()
        row_idx = 4
        
        for speler in spelers:
            totalen = self.db.get_totaal_statistieken_speler(speler['id'])
            
            # Speler
            cell = ws.cell(row=row_idx, column=1)
            cell.value = speler['naam']
            cell.border = border
            cell.font = Font(bold=True)
            
            # Totaal minuten
            cell = ws.cell(row=row_idx, column=2)
            cell.value = totalen.get('totaal_minuten', 0)
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            
            # Doelpunten
            cell = ws.cell(row=row_idx, column=3)
            cell.value = totalen.get('totaal_doelpunten', 0)
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            
            # Gele kaarten
            cell = ws.cell(row=row_idx, column=4)
            cell.value = totalen.get('totaal_gele_kaarten', 0)
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            
            # Rode kaarten
            cell = ws.cell(row=row_idx, column=5)
            cell.value = totalen.get('totaal_rode_kaarten', 0)
            cell.border = border
            cell.alignment = Alignment(horizontal='center')
            
            row_idx += 1
        
        # Statistieken per wedstrijd sectie
        row_idx += 2
        ws.cell(row=row_idx, column=1).value = "Statistieken per Wedstrijd"
        ws.cell(row=row_idx, column=1).font = title_font
        ws.merge_cells(f'A{row_idx}:E{row_idx}')
        
        row_idx += 2
        
        # Headers voor wedstrijden
        headers_wedstrijd = ['Datum', 'Tegenstander', 'Doelpunten', 'Gele Kaarten', 'Rode Kaarten']
        for col_idx, header in enumerate(headers_wedstrijd, start=1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.value = header
            cell.fill = header_fill
            cell.font = header_font
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        row_idx += 1
        
        # Data per wedstrijd
        wedstrijden = self.db.get_all_wedstrijden()
        for wedstrijd in wedstrijden:
            stats = self.db.get_statistieken_by_wedstrijd(wedstrijd['id'])
            
            totaal_doelpunten_wed = sum(s['doelpunten'] for s in stats)
            totaal_gele_wed = sum(s['gele_kaarten'] for s in stats)
            totaal_rode_wed = sum(s['rode_kaarten'] for s in stats)
            
            # Datum
            cell = ws.cell(row=row_idx, column=1)
            cell.value = wedstrijd['datum']
            cell.border = border
            
            # Tegenstander
            cell = ws.cell(row=row_idx, column=2)
            cell.value = wedstrijd.get('tegenstander', '')
            cell.border = border
            
            # Totalen
            ws.cell(row=row_idx, column=3).value = totaal_doelpunten_wed
            ws.cell(row=row_idx, column=3).border = border
            ws.cell(row=row_idx, column=3).alignment = Alignment(horizontal='center')
            
            ws.cell(row=row_idx, column=4).value = totaal_gele_wed
            ws.cell(row=row_idx, column=4).border = border
            ws.cell(row=row_idx, column=4).alignment = Alignment(horizontal='center')
            
            ws.cell(row=row_idx, column=5).value = totaal_rode_wed
            ws.cell(row=row_idx, column=5).border = border
            ws.cell(row=row_idx, column=5).alignment = Alignment(horizontal='center')
            
            row_idx += 1
        
        # Kolom breedtes
        ws.column_dimensions['A'].width = 15
        ws.column_dimensions['B'].width = 18
        ws.column_dimensions['C'].width = 12
        ws.column_dimensions['D'].width = 14
        ws.column_dimensions['E'].width = 14
    
    def import_from_excel(self, filepath: str) -> bool:
        """
        Importeer data van Excel bestand naar database
        Returns: True als succesvol
        """
        try:
            wb = openpyxl.load_workbook(filepath)
            
            # Lees Speelminuten sheet
            if "Speelminuten" not in wb.sheetnames:
                print("Geen 'Speelminuten' sheet gevonden")
                return False
            
            ws = wb["Speelminuten"]
            
            # Lees wedstrijd datums uit eerste rij (vanaf kolom 2)
            wedstrijden_map = {}  # datum -> wedstrijd_id
            col_idx = 2
            while True:
                cell = ws.cell(row=1, column=col_idx)
                if not cell.value:
                    break
                datum = str(cell.value)
                
                # Voeg wedstrijd toe als die nog niet bestaat
                existing_wedstrijden = self.db.get_all_wedstrijden()
                existing_datum = next((w for w in existing_wedstrijden if w['datum'] == datum), None)
                
                if existing_datum:
                    wedstrijden_map[col_idx] = existing_datum['id']
                else:
                    wedstrijd_id = self.db.add_wedstrijd(datum)
                    wedstrijden_map[col_idx] = wedstrijd_id
                
                col_idx += 1
            
            # Lees spelers en hun minuten
            row_idx = 2
            while True:
                speler_cell = ws.cell(row=row_idx, column=1)
                if not speler_cell.value:
                    break
                
                speler_naam = str(speler_cell.value)
                
                # Voeg speler toe als die nog niet bestaat
                existing_spelers = self.db.get_all_spelers()
                existing_speler = next((s for s in existing_spelers if s['naam'] == speler_naam), None)
                
                if existing_speler:
                    speler_id = existing_speler['id']
                else:
                    speler_id = self.db.add_speler(speler_naam)
                
                # Lees minuten per wedstrijd
                for col_idx, wedstrijd_id in wedstrijden_map.items():
                    minuten_cell = ws.cell(row=row_idx, column=col_idx)
                    if minuten_cell.value:
                        try:
                            minuten = int(minuten_cell.value)
                            self.db.set_speelminuten(speler_id, wedstrijd_id, minuten)
                        except (ValueError, TypeError):
                            pass
                
                row_idx += 1
            
            return True
        except Exception as e:
            print(f"Error importing from Excel: {e}")
            return False


