"""
Database module voor VoetbalStat applicatie
Beheert SQLite database voor spelers, wedstrijden en statistieken
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class Database:
    def __init__(self, db_path: str = "voetbalstat.db"):
        """Initialiseer database connectie"""
        self.db_path = db_path
        self.conn = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Maak verbinding met de database"""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row  # Gebruik Row factory voor dict-achtige toegang
        
    def create_tables(self):
        """Creëer database tabellen indien niet bestaand"""
        cursor = self.conn.cursor()
        
        # Spelers tabel
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS spelers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL UNIQUE,
                actief INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Wedstrijden tabel
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS wedstrijden (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                datum TEXT NOT NULL,
                tegenstander TEXT,
                locatie TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Speelminuten tabel
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS speelminuten (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                speler_id INTEGER NOT NULL,
                wedstrijd_id INTEGER NOT NULL,
                minuten INTEGER DEFAULT 0,
                FOREIGN KEY (speler_id) REFERENCES spelers(id) ON DELETE CASCADE,
                FOREIGN KEY (wedstrijd_id) REFERENCES wedstrijden(id) ON DELETE CASCADE,
                UNIQUE(speler_id, wedstrijd_id)
            )
        """)
        
        # Statistieken tabel
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS statistieken (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                speler_id INTEGER NOT NULL,
                wedstrijd_id INTEGER NOT NULL,
                doelpunten INTEGER DEFAULT 0,
                gele_kaarten INTEGER DEFAULT 0,
                rode_kaarten INTEGER DEFAULT 0,
                FOREIGN KEY (speler_id) REFERENCES spelers(id) ON DELETE CASCADE,
                FOREIGN KEY (wedstrijd_id) REFERENCES wedstrijden(id) ON DELETE CASCADE,
                UNIQUE(speler_id, wedstrijd_id)
            )
        """)
        
        # Settings tabel
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        
        self.conn.commit()
    
    # ========== SPELERS CRUD ==========
    
    def add_speler(self, naam: str) -> int:
        """Voeg nieuwe speler toe"""
        cursor = self.conn.cursor()
        try:
            cursor.execute("INSERT INTO spelers (naam, actief) VALUES (?, 1)", (naam,))
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError(f"Speler '{naam}' bestaat al")
    
    def get_all_spelers(self, only_active: bool = True) -> List[Dict]:
        """Haal alle spelers op"""
        cursor = self.conn.cursor()
        if only_active:
            cursor.execute("SELECT * FROM spelers WHERE actief = 1 ORDER BY naam")
        else:
            cursor.execute("SELECT * FROM spelers ORDER BY naam")
        return [dict(row) for row in cursor.fetchall()]
    
    def get_speler(self, speler_id: int) -> Optional[Dict]:
        """Haal specifieke speler op"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM spelers WHERE id = ?", (speler_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def update_speler(self, speler_id: int, naam: str, actief: bool = True):
        """Update speler gegevens"""
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE spelers SET naam = ?, actief = ? WHERE id = ?",
            (naam, 1 if actief else 0, speler_id)
        )
        self.conn.commit()
    
    def delete_speler(self, speler_id: int):
        """Verwijder speler (cascade delete van gerelateerde data)"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM spelers WHERE id = ?", (speler_id,))
        self.conn.commit()
    
    # ========== WEDSTRIJDEN CRUD ==========
    
    def add_wedstrijd(self, datum: str, tegenstander: str = "", locatie: str = "") -> int:
        """Voeg nieuwe wedstrijd toe"""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO wedstrijden (datum, tegenstander, locatie) VALUES (?, ?, ?)",
            (datum, tegenstander, locatie)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_all_wedstrijden(self) -> List[Dict]:
        """Haal alle wedstrijden op, gesorteerd op datum (nieuwste eerst)"""
        cursor = self.conn.cursor()
        # Sorteer op datum in omgekeerde volgorde (future to past)
        cursor.execute("""
            SELECT * FROM wedstrijden 
            ORDER BY 
                substr(datum, 7, 4) || '-' || substr(datum, 4, 2) || '-' || substr(datum, 1, 2) DESC
        """)
        return [dict(row) for row in cursor.fetchall()]
    
    def get_wedstrijd(self, wedstrijd_id: int) -> Optional[Dict]:
        """Haal specifieke wedstrijd op"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM wedstrijden WHERE id = ?", (wedstrijd_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def update_wedstrijd(self, wedstrijd_id: int, datum: str, tegenstander: str = "", locatie: str = ""):
        """Update wedstrijd gegevens"""
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE wedstrijden SET datum = ?, tegenstander = ?, locatie = ? WHERE id = ?",
            (datum, tegenstander, locatie, wedstrijd_id)
        )
        self.conn.commit()
    
    def delete_wedstrijd(self, wedstrijd_id: int):
        """Verwijder wedstrijd (cascade delete van gerelateerde data)"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM wedstrijden WHERE id = ?", (wedstrijd_id,))
        self.conn.commit()
    
    # ========== SPEELMINUTEN CRUD ==========
    
    def set_speelminuten(self, speler_id: int, wedstrijd_id: int, minuten: int):
        """Zet/update speelminuten voor speler in wedstrijd"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO speelminuten (speler_id, wedstrijd_id, minuten)
            VALUES (?, ?, ?)
            ON CONFLICT(speler_id, wedstrijd_id) 
            DO UPDATE SET minuten = ?
        """, (speler_id, wedstrijd_id, minuten, minuten))
        self.conn.commit()
    
    def get_speelminuten(self, speler_id: int, wedstrijd_id: int) -> int:
        """Haal speelminuten op voor speler in wedstrijd"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT minuten FROM speelminuten WHERE speler_id = ? AND wedstrijd_id = ?",
            (speler_id, wedstrijd_id)
        )
        row = cursor.fetchone()
        return row['minuten'] if row else 0
    
    def get_all_speelminuten(self) -> List[Dict]:
        """Haal alle speelminuten op"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM speelminuten")
        return [dict(row) for row in cursor.fetchall()]
    
    def get_speelminuten_by_speler(self, speler_id: int) -> List[Dict]:
        """Haal alle speelminuten voor specifieke speler"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT sm.*, w.datum, w.tegenstander 
            FROM speelminuten sm
            JOIN wedstrijden w ON sm.wedstrijd_id = w.id
            WHERE sm.speler_id = ?
            ORDER BY w.datum
        """, (speler_id,))
        return [dict(row) for row in cursor.fetchall()]
    
    # ========== STATISTIEKEN CRUD ==========
    
    def set_statistieken(self, speler_id: int, wedstrijd_id: int, 
                        doelpunten: int = 0, gele_kaarten: int = 0, rode_kaarten: int = 0):
        """Zet/update statistieken voor speler in wedstrijd"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO statistieken (speler_id, wedstrijd_id, doelpunten, gele_kaarten, rode_kaarten)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(speler_id, wedstrijd_id) 
            DO UPDATE SET doelpunten = ?, gele_kaarten = ?, rode_kaarten = ?
        """, (speler_id, wedstrijd_id, doelpunten, gele_kaarten, rode_kaarten,
              doelpunten, gele_kaarten, rode_kaarten))
        self.conn.commit()
    
    def get_statistieken(self, speler_id: int, wedstrijd_id: int) -> Dict:
        """Haal statistieken op voor speler in wedstrijd"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM statistieken WHERE speler_id = ? AND wedstrijd_id = ?",
            (speler_id, wedstrijd_id)
        )
        row = cursor.fetchone()
        if row:
            return dict(row)
        return {'doelpunten': 0, 'gele_kaarten': 0, 'rode_kaarten': 0}
    
    def get_statistieken_by_speler(self, speler_id: int) -> List[Dict]:
        """Haal alle statistieken voor specifieke speler"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT s.*, w.datum, w.tegenstander 
            FROM statistieken s
            JOIN wedstrijden w ON s.wedstrijd_id = w.id
            WHERE s.speler_id = ?
            ORDER BY w.datum
        """, (speler_id,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_totaal_statistieken_speler(self, speler_id: int) -> Dict:
        """Haal totale statistieken voor speler"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT 
                COALESCE(SUM(minuten), 0) as totaal_minuten,
                COALESCE(SUM(doelpunten), 0) as totaal_doelpunten,
                COALESCE(SUM(gele_kaarten), 0) as totaal_gele_kaarten,
                COALESCE(SUM(rode_kaarten), 0) as totaal_rode_kaarten
            FROM speelminuten sm
            LEFT JOIN statistieken s ON sm.speler_id = s.speler_id AND sm.wedstrijd_id = s.wedstrijd_id
            WHERE sm.speler_id = ?
        """, (speler_id,))
        row = cursor.fetchone()
        return dict(row) if row else {
            'totaal_minuten': 0, 'totaal_doelpunten': 0, 
            'totaal_gele_kaarten': 0, 'totaal_rode_kaarten': 0
        }
    
    def get_statistieken_by_wedstrijd(self, wedstrijd_id: int) -> List[Dict]:
        """Haal alle statistieken voor specifieke wedstrijd"""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT 
                sp.naam as speler_naam,
                COALESCE(sm.minuten, 0) as minuten,
                COALESCE(s.doelpunten, 0) as doelpunten,
                COALESCE(s.gele_kaarten, 0) as gele_kaarten,
                COALESCE(s.rode_kaarten, 0) as rode_kaarten
            FROM spelers sp
            LEFT JOIN speelminuten sm ON sp.id = sm.speler_id AND sm.wedstrijd_id = ?
            LEFT JOIN statistieken s ON sp.id = s.speler_id AND s.wedstrijd_id = ?
            WHERE sp.actief = 1
            ORDER BY sp.naam
        """, (wedstrijd_id, wedstrijd_id))
        return [dict(row) for row in cursor.fetchall()]
    
    # ========== DATA GRID HELPERS ==========
    
    def get_speelminuten_grid(self) -> Tuple[List[Dict], List[Dict], Dict]:
        """
        Haal data voor speelminuten grid
        Returns: (spelers_list, wedstrijden_list, minuten_dict)
        minuten_dict[speler_id][wedstrijd_id] = minuten
        """
        spelers = self.get_all_spelers()
        wedstrijden = self.get_all_wedstrijden()
        
        # Bouw minuten dictionary
        minuten_dict = {}
        for speler in spelers:
            minuten_dict[speler['id']] = {}
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT speler_id, wedstrijd_id, minuten FROM speelminuten")
        for row in cursor.fetchall():
            row_dict = dict(row)
            if row_dict['speler_id'] in minuten_dict:
                minuten_dict[row_dict['speler_id']][row_dict['wedstrijd_id']] = row_dict['minuten']
        
        return spelers, wedstrijden, minuten_dict
    
    def clear_all_data(self):
        """Wis alle data (voor testing/reset)"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM statistieken")
        cursor.execute("DELETE FROM speelminuten")
        cursor.execute("DELETE FROM wedstrijden")
        cursor.execute("DELETE FROM spelers")
        cursor.execute("DELETE FROM settings")
        self.conn.commit()
    
    # ========== SETTINGS ==========
    
    def get_season_name(self) -> Optional[str]:
        """Haal seizoensnaam op"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = 'season_name'")
        row = cursor.fetchone()
        return row['value'] if row else None
    
    def set_season_name(self, name: str):
        """Sla seizoensnaam op"""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO settings (key, value) VALUES ('season_name', ?)
            ON CONFLICT(key) DO UPDATE SET value = ?
        """, (name, name))
        self.conn.commit()
    
    def is_first_run(self) -> bool:
        """Check of dit de eerste keer is dat de app draait (geen seizoensnaam ingesteld)"""
        return self.get_season_name() is None
    
    def close(self):
        """Sluit database connectie"""
        if self.conn:
            self.conn.close()

