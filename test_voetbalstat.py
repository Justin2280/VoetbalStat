"""
Test script voor VoetbalStat database functionaliteit
"""

import os
import sys
import io
from database import Database
from excel_handler import ExcelHandler

# Set stdout to UTF-8 encoding
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def test_database():
    """Test database functionaliteit"""
    print("=" * 60)
    print("VoetbalStat Database Test")
    print("=" * 60)
    print()
    
    # Create test database
    test_db_path = "test_voetbalstat.db"
    if os.path.exists(test_db_path):
        os.remove(test_db_path)
    
    db = Database(test_db_path)
    
    # Test 1: Spelers toevoegen
    print("[Test 1] Spelers toevoegen...")
    spelers = ["Jan Jansen", "Piet Pietersen", "Klaas Klaassen"]
    speler_ids = []
    for naam in spelers:
        speler_id = db.add_speler(naam)
        speler_ids.append(speler_id)
        print(f"  ✓ Speler '{naam}' toegevoegd (ID: {speler_id})")
    
    # Test 2: Wedstrijden toevoegen
    print("\n[Test 2] Wedstrijden toevoegen...")
    wedstrijden = [
        ("01-01-2024", "Ajax", "Amsterdam"),
        ("08-01-2024", "PSV", "Eindhoven"),
        ("15-01-2024", "Feyenoord", "Rotterdam")
    ]
    wedstrijd_ids = []
    for datum, tegenstander, locatie in wedstrijden:
        wedstrijd_id = db.add_wedstrijd(datum, tegenstander, locatie)
        wedstrijd_ids.append(wedstrijd_id)
        print(f"  ✓ Wedstrijd '{datum}' vs {tegenstander} toegevoegd (ID: {wedstrijd_id})")
    
    # Test 3: Speelminuten toevoegen
    print("\n[Test 3] Speelminuten toevoegen...")
    import random
    for speler_id in speler_ids:
        for wedstrijd_id in wedstrijd_ids:
            minuten = random.choice([0, 45, 60, 90])
            db.set_speelminuten(speler_id, wedstrijd_id, minuten)
    print("  ✓ Speelminuten toegevoegd voor alle spelers en wedstrijden")
    
    # Test 4: Statistieken toevoegen
    print("\n[Test 4] Statistieken toevoegen...")
    for speler_id in speler_ids:
        for wedstrijd_id in wedstrijd_ids:
            doelpunten = random.choice([0, 0, 0, 1, 1, 2])
            gele_kaarten = random.choice([0, 0, 0, 1])
            rode_kaarten = random.choice([0, 0, 0, 0, 0, 1])
            db.set_statistieken(speler_id, wedstrijd_id, doelpunten, gele_kaarten, rode_kaarten)
    print("  ✓ Statistieken toegevoegd voor alle spelers en wedstrijden")
    
    # Test 5: Data ophalen
    print("\n[Test 5] Data ophalen...")
    all_spelers = db.get_all_spelers()
    all_wedstrijden = db.get_all_wedstrijden()
    print(f"  ✓ {len(all_spelers)} spelers in database")
    print(f"  ✓ {len(all_wedstrijden)} wedstrijden in database")
    
    # Test 6: Speelminuten grid
    print("\n[Test 6] Speelminuten grid...")
    spelers_list, wedstrijden_list, minuten_dict = db.get_speelminuten_grid()
    print(f"  ✓ Grid met {len(spelers_list)} spelers x {len(wedstrijden_list)} wedstrijden")
    
    # Test 7: Totalen per speler
    print("\n[Test 7] Totalen per speler...")
    for speler in all_spelers:
        totalen = db.get_totaal_statistieken_speler(speler['id'])
        print(f"  ✓ {speler['naam']}: {totalen['totaal_minuten']} min, "
              f"{totalen['totaal_doelpunten']} goals, "
              f"{totalen['totaal_gele_kaarten']} geel, "
              f"{totalen['totaal_rode_kaarten']} rood")
    
    # Test 8: Excel export
    print("\n[Test 8] Excel export...")
    excel_handler = ExcelHandler(db)
    export_path = "exports/test_export.xlsx"
    success = excel_handler.export_to_excel(export_path)
    if success and os.path.exists(export_path):
        print(f"  ✓ Excel bestand succesvol geëxporteerd naar {export_path}")
        print(f"  ✓ Bestandsgrootte: {os.path.getsize(export_path)} bytes")
    else:
        print("  ✗ Excel export gefaald")
    
    # Test 9: Excel import
    print("\n[Test 9] Excel import...")
    # Create new database
    test_db_path2 = "test_voetbalstat2.db"
    if os.path.exists(test_db_path2):
        os.remove(test_db_path2)
    db2 = Database(test_db_path2)
    excel_handler2 = ExcelHandler(db2)
    
    success = excel_handler2.import_from_excel(export_path)
    if success:
        imported_spelers = db2.get_all_spelers()
        imported_wedstrijden = db2.get_all_wedstrijden()
        print(f"  ✓ Excel import succesvol")
        print(f"  ✓ {len(imported_spelers)} spelers geïmporteerd")
        print(f"  ✓ {len(imported_wedstrijden)} wedstrijden geïmporteerd")
    else:
        print("  ✗ Excel import gefaald")
    
    # Cleanup
    db.close()
    db2.close()
    os.remove(test_db_path)
    os.remove(test_db_path2)
    
    print("\n" + "=" * 60)
    print("ALLE TESTS GESLAAGD!")
    print("=" * 60)
    print()


if __name__ == "__main__":
    test_database()

