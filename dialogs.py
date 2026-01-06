"""
Dialogs voor VoetbalStat applicatie
Input dialogs voor nieuwe spelers, wedstrijden en statistieken
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QDateEdit, QSpinBox, QFormLayout, QMessageBox
)
from PyQt5.QtCore import QDate, Qt
from datetime import datetime


class AddSpelerDialog(QDialog):
    """Dialog voor nieuwe speler toevoegen"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Nieuwe Speler Toevoegen")
        self.setModal(True)
        self.speler_naam = None
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Form
        form_layout = QFormLayout()
        
        self.naam_input = QLineEdit()
        self.naam_input.setPlaceholderText("Voer spelersnaam in...")
        form_layout.addRow("Naam:", self.naam_input)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_ok = QPushButton("Toevoegen")
        self.btn_ok.clicked.connect(self.accept_dialog)
        self.btn_cancel = QPushButton("Annuleren")
        self.btn_cancel.clicked.connect(self.reject)
        
        button_layout.addWidget(self.btn_ok)
        button_layout.addWidget(self.btn_cancel)
        
        layout.addLayout(button_layout)
        
        # Set focus op naam input
        self.naam_input.setFocus()
    
    def accept_dialog(self):
        """Valideer en accepteer"""
        naam = self.naam_input.text().strip()
        if not naam:
            QMessageBox.warning(self, "Fout", "Voer een naam in")
            return
        
        self.speler_naam = naam
        self.accept()
    
    def get_naam(self):
        """Return ingevoerde naam"""
        return self.speler_naam


class AddWedstrijdDialog(QDialog):
    """Dialog voor nieuwe wedstrijd toevoegen"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Nieuwe Wedstrijd Toevoegen")
        self.setModal(True)
        self.wedstrijd_data = None
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Form
        form_layout = QFormLayout()
        
        # Datum
        self.datum_input = QDateEdit()
        self.datum_input.setCalendarPopup(True)
        self.datum_input.setDate(QDate.currentDate())
        self.datum_input.setDisplayFormat("dd-MM-yyyy")
        form_layout.addRow("Datum:", self.datum_input)
        
        # Tegenstander
        self.tegenstander_input = QLineEdit()
        self.tegenstander_input.setPlaceholderText("Naam tegenstander (optioneel)...")
        form_layout.addRow("Tegenstander:", self.tegenstander_input)
        
        # Locatie
        self.locatie_input = QLineEdit()
        self.locatie_input.setPlaceholderText("Locatie (optioneel)...")
        form_layout.addRow("Locatie:", self.locatie_input)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_ok = QPushButton("Toevoegen")
        self.btn_ok.clicked.connect(self.accept_dialog)
        self.btn_cancel = QPushButton("Annuleren")
        self.btn_cancel.clicked.connect(self.reject)
        
        button_layout.addWidget(self.btn_ok)
        button_layout.addWidget(self.btn_cancel)
        
        layout.addLayout(button_layout)
    
    def accept_dialog(self):
        """Accepteer dialog"""
        datum = self.datum_input.date().toString("dd-MM-yyyy")
        tegenstander = self.tegenstander_input.text().strip()
        locatie = self.locatie_input.text().strip()
        
        self.wedstrijd_data = {
            'datum': datum,
            'tegenstander': tegenstander,
            'locatie': locatie
        }
        self.accept()
    
    def get_data(self):
        """Return ingevoerde data"""
        return self.wedstrijd_data


class EditStatistiekenDialog(QDialog):
    """Dialog voor statistieken bewerken voor speler in wedstrijd"""
    def __init__(self, speler_naam, wedstrijd_datum, current_stats=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Statistieken: {speler_naam} - {wedstrijd_datum}")
        self.setModal(True)
        self.current_stats = current_stats or {}
        self.stats_data = None
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Info label
        info_label = QLabel("Voer statistieken in voor deze wedstrijd:")
        layout.addWidget(info_label)
        
        # Form
        form_layout = QFormLayout()
        
        # Doelpunten
        self.doelpunten_input = QSpinBox()
        self.doelpunten_input.setMinimum(0)
        self.doelpunten_input.setMaximum(20)
        self.doelpunten_input.setValue(self.current_stats.get('doelpunten', 0))
        form_layout.addRow("Doelpunten:", self.doelpunten_input)
        
        # Gele kaarten
        self.gele_kaarten_input = QSpinBox()
        self.gele_kaarten_input.setMinimum(0)
        self.gele_kaarten_input.setMaximum(5)
        self.gele_kaarten_input.setValue(self.current_stats.get('gele_kaarten', 0))
        form_layout.addRow("Gele Kaarten:", self.gele_kaarten_input)
        
        # Rode kaarten
        self.rode_kaarten_input = QSpinBox()
        self.rode_kaarten_input.setMinimum(0)
        self.rode_kaarten_input.setMaximum(2)
        self.rode_kaarten_input.setValue(self.current_stats.get('rode_kaarten', 0))
        form_layout.addRow("Rode Kaarten:", self.rode_kaarten_input)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_ok = QPushButton("Opslaan")
        self.btn_ok.clicked.connect(self.accept_dialog)
        self.btn_cancel = QPushButton("Annuleren")
        self.btn_cancel.clicked.connect(self.reject)
        
        button_layout.addWidget(self.btn_ok)
        button_layout.addWidget(self.btn_cancel)
        
        layout.addLayout(button_layout)
    
    def accept_dialog(self):
        """Accepteer dialog"""
        self.stats_data = {
            'doelpunten': self.doelpunten_input.value(),
            'gele_kaarten': self.gele_kaarten_input.value(),
            'rode_kaarten': self.rode_kaarten_input.value()
        }
        self.accept()
    
    def get_data(self):
        """Return ingevoerde statistieken"""
        return self.stats_data


class SeasonNameDialog(QDialog):
    """Dialog voor seizoensnaam invoeren"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Seizoensnaam")
        self.setModal(True)
        self.season_name = None
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Info label
        info_label = QLabel("Welkom bij VoetbalStat!\n\nVoer de naam van het seizoen in:")
        layout.addWidget(info_label)
        
        # Form
        form_layout = QFormLayout()
        
        self.naam_input = QLineEdit()
        self.naam_input.setPlaceholderText("Bijvoorbeeld: 2024-2025")
        form_layout.addRow("Naam van het seizoen:", self.naam_input)
        
        layout.addLayout(form_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_ok = QPushButton("OK")
        self.btn_ok.clicked.connect(self.accept_dialog)
        self.btn_cancel = QPushButton("Annuleren")
        self.btn_cancel.clicked.connect(self.reject)
        
        button_layout.addWidget(self.btn_ok)
        button_layout.addWidget(self.btn_cancel)
        
        layout.addLayout(button_layout)
        
        # Set focus op naam input
        self.naam_input.setFocus()
    
    def accept_dialog(self):
        """Valideer en accepteer"""
        naam = self.naam_input.text().strip()
        if not naam:
            QMessageBox.warning(self, "Fout", "Voer een seizoensnaam in")
            return
        
        self.season_name = naam
        self.accept()
    
    def get_season_name(self):
        """Return ingevoerde seizoensnaam"""
        return self.season_name


