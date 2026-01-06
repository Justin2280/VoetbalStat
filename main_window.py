"""
Main Window voor VoetbalStat applicatie
Hoofd GUI met tabs voor speelminuten, speler details en statistieken
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
    QTableWidget, QTableWidgetItem, QPushButton, QLabel, QComboBox,
    QMenuBar, QMenu, QAction, QFileDialog, QMessageBox, QHeaderView,
    QAbstractItemView, QTableView
)
from PyQt5.QtCore import Qt, pyqtSignal, QObject, QRect
from PyQt5.QtGui import QFont, QColor
from datetime import datetime
import os

from dialogs import AddSpelerDialog, AddWedstrijdDialog, EditStatistiekenDialog, SeasonNameDialog
from version import __version__, __author__, __copyright__, __app_name__


class FrozenTableWidget(QTableWidget):
    """QTableWidget met frozen eerste kolom"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.frozen_column = QTableView(self)
        self.init_frozen_column()
    
    def init_frozen_column(self):
        """Initialiseer frozen column view"""
        self.frozen_column.setFocusPolicy(Qt.NoFocus)
        # Keep horizontal header visible for frozen column
        self.frozen_column.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.frozen_column.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.frozen_column.setStyleSheet("""
            QTableView { 
                border: none;
                background-color: #f8f9fa;
            }
        """)
        self.frozen_column.setSelectionMode(QAbstractItemView.SingleSelection)
        self.frozen_column.setSelectionBehavior(QAbstractItemView.SelectRows)
        
        # Synchroniseer met main table
        self.horizontalHeader().sectionResized.connect(self.update_frozen_column_geometry)
        self.horizontalHeader().sectionResized.connect(self.sync_header_heights)
        self.horizontalHeader().sectionResized.connect(self.sync_header_section_width)
        self.verticalHeader().sectionResized.connect(self.update_frozen_column_geometry)
        self.verticalHeader().sectionResized.connect(self.sync_row_heights)
        
        # Sync scrollbars - main table controls frozen column
        main_scroll = self.verticalScrollBar()
        frozen_scroll = self.frozen_column.verticalScrollBar()
        
        # When main table scrolls, update frozen column
        def sync_scroll(value):
            if frozen_scroll.value() != value:
                frozen_scroll.blockSignals(True)
                frozen_scroll.setValue(value)
                frozen_scroll.blockSignals(False)
        
        main_scroll.valueChanged.connect(sync_scroll)
        
        def sync_range():
            frozen_scroll.blockSignals(True)
            frozen_scroll.setRange(main_scroll.minimum(), main_scroll.maximum())
            frozen_scroll.setValue(main_scroll.value())
            frozen_scroll.blockSignals(False)
        
        main_scroll.rangeChanged.connect(sync_range)
    
    def sync_row_heights(self, logicalIndex, oldSize, newSize):
        """Sync individual row heights between main table and frozen column"""
        if logicalIndex >= 0 and logicalIndex < self.rowCount():
            self.frozen_column.verticalHeader().blockSignals(True)
            self.frozen_column.verticalHeader().resizeSection(logicalIndex, newSize)
            self.frozen_column.verticalHeader().blockSignals(False)
    
    def sync_header_heights(self, logicalIndex, oldSize, newSize):
        """Sync horizontal header height between main table and frozen column"""
        if logicalIndex == 0:  # Only sync for first column header
            header_height = self.horizontalHeader().height()
            self.frozen_column.horizontalHeader().setFixedHeight(header_height)
            self.update_frozen_column_geometry()
    
    def sync_header_section_width(self, logicalIndex, oldSize, newSize):
        """Sync horizontal header section width for first column"""
        if logicalIndex == 0:
            self.frozen_column.horizontalHeader().blockSignals(True)
            self.frozen_column.horizontalHeader().resizeSection(0, newSize)
            self.frozen_column.horizontalHeader().blockSignals(False)
            self.update_frozen_column_geometry()
    
    def update_frozen_column_geometry(self):
        """Update frozen column geometry"""
        if self.columnCount() > 0:
            header_height = self.horizontalHeader().height()
            vheader_width = self.verticalHeader().width()
            column_width = self.columnWidth(0)
            frame_width = self.frameWidth()
            
            # Calculate exact position - frozen column includes header
            x_pos = frame_width
            y_pos = frame_width
            total_width = vheader_width + column_width
            total_height = header_height + self.viewport().height()
            
            # Position frozen column to align exactly with main table (including header)
            self.frozen_column.setGeometry(x_pos, y_pos, total_width, total_height)
            
            # Ensure vertical header width matches exactly
            self.frozen_column.verticalHeader().setFixedWidth(vheader_width)
            
            # Ensure horizontal header height matches
            self.frozen_column.horizontalHeader().setFixedHeight(header_height)
            
            # Sync vertical scroll position precisely - use blockSignals to prevent loops
            frozen_scroll = self.frozen_column.verticalScrollBar()
            main_scroll = self.verticalScrollBar()
            if frozen_scroll.value() != main_scroll.value():
                frozen_scroll.blockSignals(True)
                frozen_scroll.setValue(main_scroll.value())
                frozen_scroll.blockSignals(False)
    
    def resizeEvent(self, event):
        """Handle resize event"""
        super().resizeEvent(event)
        self.update_frozen_column_geometry()
    
    def scrollTo(self, index, hint):
        """Override scroll to prevent scrolling frozen column"""
        if index.column() > 0:
            super().scrollTo(index, hint)
    
    def moveCursor(self, cursorAction, modifiers):
        """Override to keep frozen column in sync"""
        current = super().moveCursor(cursorAction, modifiers)
        if current.column() == 0:
            # If we're in the frozen column, don't scroll horizontally
            return current
        return current
    
    def setup_frozen_column(self):
        """Setup frozen column met current table data"""
        self.frozen_column.setModel(self.model())
        self.frozen_column.setSelectionModel(self.selectionModel())
        
        # Hide all columns except first
        for col in range(1, self.columnCount()):
            self.frozen_column.setColumnHidden(col, True)
        
        # Match vertical header width first
        vheader_width = self.verticalHeader().width()
        self.frozen_column.verticalHeader().setMinimumWidth(vheader_width)
        self.frozen_column.verticalHeader().setMaximumWidth(vheader_width)
        self.frozen_column.verticalHeader().setFixedWidth(vheader_width)
        
        # Match horizontal header height
        header_height = self.horizontalHeader().height()
        self.frozen_column.horizontalHeader().setFixedHeight(header_height)
        
        # Match default section size
        default_size = self.verticalHeader().defaultSectionSize()
        self.frozen_column.verticalHeader().setDefaultSectionSize(default_size)
        
        # Sync all row heights individually
        for row in range(self.rowCount()):
            row_height = self.verticalHeader().sectionSize(row)
            self.frozen_column.verticalHeader().resizeSection(row, row_height)
        
        # Match column width
        self.frozen_column.setColumnWidth(0, self.columnWidth(0))
        
        # Match horizontal header section width for first column
        header_section_width = self.horizontalHeader().sectionSize(0)
        self.frozen_column.horizontalHeader().resizeSection(0, header_section_width)
        
        # Update geometry after all setup
        self.update_frozen_column_geometry()
        self.frozen_column.show()
        
        # Force a repaint to ensure alignment
        self.frozen_column.viewport().update()
    
    def connect_frozen_column_click(self, handler):
        """Connect frozen column clicks to handler"""
        # Disconnect any existing connections first
        try:
            self.frozen_column.clicked.disconnect()
        except TypeError:
            pass  # No connections to disconnect
        
        # Connect clicked signal from frozen column
        # The clicked signal provides a QModelIndex, we need to convert it to row, col
        def on_frozen_clicked(index):
            if index.isValid() and index.column() == 0:
                # Forward as cellClicked(row, col) to match QTableWidget signal
                handler(index.row(), index.column())
        
        self.frozen_column.clicked.connect(on_frozen_clicked)


class SignalManager(QObject):
    """Centraal signal management voor cross-tab updates"""
    speler_added = pyqtSignal(dict)  # Emits speler dict
    wedstrijd_added = pyqtSignal(dict)  # Emits wedstrijd dict
    data_updated = pyqtSignal()  # General data update
    speler_clicked = pyqtSignal(int)  # Emits speler_id


class MainWindow(QMainWindow):
    def __init__(self, database, excel_handler):
        super().__init__()
        self.db = database
        self.excel_handler = excel_handler
        self.signals = SignalManager()
        
        self.setWindowTitle(f"{__app_name__} v{__version__}")
        self.setGeometry(100, 100, 1200, 700)
        
        self.init_ui()
        self.connect_signals()
    
    def init_ui(self):
        """Initialiseer de user interface"""
        # Menu bar
        self.create_menu_bar()
        
        # Central widget met tabs
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Tab widget
        self.tab_widget = QTabWidget()
        layout.addWidget(self.tab_widget)
        
        # Tabs
        self.speelminuten_tab = SpeelminutenTab(self.db, self.signals)
        self.speler_details_tab = SpelerDetailsTab(self.db, self.signals)
        self.statistieken_tab = StatistiekenTab(self.db, self.signals)
        
        self.tab_widget.addTab(self.speelminuten_tab, "Speelminuten")
        self.tab_widget.addTab(self.speler_details_tab, "Speler Details")
        self.tab_widget.addTab(self.statistieken_tab, "Statistieken")
        
        # Status bar
        self.statusBar().showMessage(f"{__app_name__} v{__version__} - {__copyright__}")
    
    def create_menu_bar(self):
        """Creëer menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("Bestand")
        
        # Open Excel
        open_action = QAction("Open Excel...", self)
        open_action.triggered.connect(self.open_excel)
        file_menu.addAction(open_action)
        
        # Export Excel
        export_action = QAction("Exporteer naar Excel...", self)
        export_action.setShortcut("Ctrl+E")
        export_action.triggered.connect(self.export_excel)
        file_menu.addAction(export_action)
        
        # Export and Close Season
        export_close_season_action = QAction("Exporteer en sluit seizoen", self)
        export_close_season_action.setShortcut("Ctrl+Shift+E")
        export_close_season_action.triggered.connect(self.export_and_close_season)
        file_menu.addAction(export_close_season_action)
        
        file_menu.addSeparator()
        
        # Exit
        exit_action = QAction("Afsluiten", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        # About
        about_action = QAction("Over VoetbalStat...", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def connect_signals(self):
        """Verbind signals voor cross-tab updates"""
        # Bij nieuwe speler/wedstrijd, refresh alle tabs
        self.signals.speler_added.connect(self.speelminuten_tab.refresh_data)
        self.signals.speler_added.connect(self.speler_details_tab.refresh_data)
        self.signals.speler_added.connect(self.statistieken_tab.refresh_data)
        
        self.signals.wedstrijd_added.connect(self.speelminuten_tab.refresh_data)
        self.signals.wedstrijd_added.connect(self.speler_details_tab.refresh_data)
        self.signals.wedstrijd_added.connect(self.statistieken_tab.refresh_data)
        
        self.signals.data_updated.connect(self.speelminuten_tab.refresh_data)
        self.signals.data_updated.connect(self.speler_details_tab.refresh_data)
        self.signals.data_updated.connect(self.statistieken_tab.refresh_data)
        
        # Bij speler klik, switch naar speler details tab
        self.signals.speler_clicked.connect(self.on_speler_clicked)
    
    def on_speler_clicked(self, speler_id):
        """Handle speler click - switch naar details tab"""
        self.speler_details_tab.select_speler(speler_id)
        self.tab_widget.setCurrentWidget(self.speler_details_tab)
    
    def open_excel(self):
        """Open en importeer Excel bestand"""
        filepath, _ = QFileDialog.getOpenFileName(
            self,
            "Open Excel bestand",
            "",
            "Excel bestanden (*.xlsx *.xls)"
        )
        
        if filepath:
            success = self.excel_handler.import_from_excel(filepath)
            if success:
                QMessageBox.information(self, "Succes", "Excel bestand succesvol geïmporteerd!")
                self.signals.data_updated.emit()
                self.statusBar().showMessage(f"Geïmporteerd: {os.path.basename(filepath)}")
            else:
                QMessageBox.warning(self, "Fout", "Fout bij importeren Excel bestand")
    
    def export_excel(self):
        """Exporteer data naar Excel bestand"""
        default_filename = f"voetbalstat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        default_path = os.path.join("exports", default_filename)
        
        filepath, _ = QFileDialog.getSaveFileName(
            self,
            "Exporteer naar Excel",
            default_path,
            "Excel bestanden (*.xlsx)"
        )
        
        if filepath:
            success = self.excel_handler.export_to_excel(filepath)
            if success:
                QMessageBox.information(self, "Succes", f"Data succesvol geëxporteerd naar:\n{filepath}")
                self.statusBar().showMessage(f"Geëxporteerd: {os.path.basename(filepath)}")
            else:
                QMessageBox.warning(self, "Fout", "Fout bij exporteren naar Excel")
    
    def export_and_close_season(self):
        """Exporteer seizoen naar Excel en start nieuw seizoen"""
        # Waarschuwing tonen
        reply = QMessageBox.warning(
            self,
            "Seizoen Afsluiten",
            "Dit zal het huidige seizoen afsluiten en een nieuw seizoen starten.\n\n"
            "Deze actie kan niet ongedaan worden.\n\n"
            "Wilt u doorgaan?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply != QMessageBox.Yes:
            return
        
        # Haal huidige seizoensnaam op
        old_season_name = self.db.get_season_name()
        if not old_season_name:
            old_season_name = "onbekend"
        
        # Vraag gebruiker om export locatie
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        default_filename = f"seizoen_{old_season_name}_{timestamp}.xlsx"
        default_path = os.path.join("exports", default_filename)
        
        # Ensure exports directory exists
        os.makedirs("exports", exist_ok=True)
        
        filepath, _ = QFileDialog.getSaveFileName(
            self,
            "Exporteer Seizoen naar Excel",
            default_path,
            "Excel bestanden (*.xlsx)"
        )
        
        if not filepath:
            # Gebruiker heeft geannuleerd
            return
        
        success = self.excel_handler.export_to_excel(filepath)
        if not success:
            QMessageBox.warning(self, "Fout", "Fout bij exporteren naar Excel. Seizoen niet afgesloten.")
            return
        
        # Sluit database connectie
        self.db.close()
        
        # Archiveer database bestand
        old_db_path = "voetbalstat.db"
        archive_db_path = f"voetbalstat_seizoen_{old_season_name}.db"
        
        try:
            # Hernoem oude database
            if os.path.exists(old_db_path):
                # Als archief al bestaat, voeg timestamp toe
                if os.path.exists(archive_db_path):
                    archive_db_path = f"voetbalstat_seizoen_{old_season_name}_{timestamp}.db"
                os.rename(old_db_path, archive_db_path)
        except Exception as e:
            QMessageBox.critical(self, "Fout", f"Fout bij archiveren database: {e}")
            # Probeer database opnieuw te openen
            from database import Database
            self.db = Database("voetbalstat.db")
            return
        
        # Creëer nieuwe database
        from database import Database
        self.db = Database("voetbalstat.db")
        
        # Update database referentie in excel_handler
        self.excel_handler.db = self.db
        
        # Vraag om nieuwe seizoensnaam
        dialog = SeasonNameDialog(self)
        if dialog.exec_() == SeasonNameDialog.Accepted:
            new_season_name = dialog.get_season_name()
            self.db.set_season_name(new_season_name)
        else:
            # Als gebruiker annuleert, gebruik een standaard naam
            new_season_name = f"Seizoen_{datetime.now().year}"
            self.db.set_season_name(new_season_name)
        
        # Update database referentie in alle tabs
        self.speelminuten_tab.db = self.db
        self.speler_details_tab.db = self.db
        self.statistieken_tab.db = self.db
        
        # Refresh alle tabs
        self.signals.data_updated.emit()
        
        # Toon succesbericht
        QMessageBox.information(
            self,
            "Succes",
            f"Seizoen '{old_season_name}' succesvol afgesloten.\n\n"
            f"Geëxporteerd naar: {os.path.basename(filepath)}\n"
            f"Database gearchiveerd als: {archive_db_path}\n\n"
            f"Nieuw seizoen '{new_season_name}' gestart."
        )
        
        self.statusBar().showMessage(f"Nieuw seizoen '{new_season_name}' gestart")
    
    def show_about(self):
        """Toon About dialog"""
        about_text = f"""
<h2>{__app_name__}</h2>
<p><b>Versie:</b> {__version__}</p>
<p><b>Auteur:</b> {__author__}</p>
<p>{__copyright__}</p>
<hr>
<p>Een desktop applicatie voor het bijhouden van voetbal statistieken 
met professionele Excel export functionaliteit.</p>
<p><b>Features:</b></p>
<ul>
<li>Dynamisch spelers en wedstrijden beheren</li>
<li>Speelminuten en statistieken bijhouden</li>
<li>Excel export met hyperlinks</li>
<li>Automatische synchronisatie</li>
<li>Data import/export</li>
</ul>
"""
        QMessageBox.about(self, f"Over {__app_name__}", about_text)


class SpeelminutenTab(QWidget):
    """Tab voor speelminuten grid"""
    def __init__(self, database, signals):
        super().__init__()
        self.db = database
        self.signals = signals
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_add_speler = QPushButton("+ Nieuwe Speler")
        self.btn_add_speler.clicked.connect(self.add_speler)
        self.btn_add_wedstrijd = QPushButton("+ Nieuwe Wedstrijd")
        self.btn_add_wedstrijd.clicked.connect(self.add_wedstrijd)
        self.btn_refresh = QPushButton("Ververs")
        self.btn_refresh.clicked.connect(self.refresh_data)
        
        button_layout.addWidget(self.btn_add_speler)
        button_layout.addWidget(self.btn_add_wedstrijd)
        button_layout.addWidget(self.btn_refresh)
        button_layout.addStretch()
        
        layout.addLayout(button_layout)
        
        # Table with frozen first column
        self.table = FrozenTableWidget()
        self.table.setEditTriggers(QAbstractItemView.DoubleClicked)
        
        # Scrollbar settings - horizontale scrollbar na 8 kolommen
        self.table.setHorizontalScrollMode(QAbstractItemView.ScrollPerPixel)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        layout.addWidget(self.table)
        
        # Connect signals ONCE
        self.table.cellClicked.connect(self.on_cell_clicked)
        self.table.cellChanged.connect(self.on_cell_changed)
        
        # Connect frozen column clicks - forward to same handler
        # We'll set this up after the frozen column is created in setup_frozen_column
        
        # Refresh data
        self.refresh_data()
    
    def refresh_data(self):
        """Refresh tabel data"""
        # Block signals tijdens update om dubbele triggers te voorkomen
        self.table.blockSignals(True)
        
        spelers, wedstrijden, minuten_dict = self.db.get_speelminuten_grid()
        
        # Setup table
        self.table.setRowCount(len(spelers))
        self.table.setColumnCount(len(wedstrijden) + 1)
        
        # Headers - include opponent name below date if available
        headers = ["Speler"] + [
            f"{w['datum']}\n{w.get('tegenstander', '')}" if w.get('tegenstander') else w['datum']
            for w in wedstrijden
        ]
        self.table.setHorizontalHeaderLabels(headers)
        
        # Data
        for row_idx, speler in enumerate(spelers):
            # Speler naam (niet editable, clickable)
            item = QTableWidgetItem(speler['naam'])
            item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            item.setForeground(QColor(0, 0, 255))
            font = QFont()
            font.setUnderline(True)
            item.setFont(font)
            item.setData(Qt.UserRole, speler['id'])  # Store speler_id
            self.table.setItem(row_idx, 0, item)
            
            # Minuten per wedstrijd
            for col_idx, wedstrijd in enumerate(wedstrijden, start=1):
                minuten = minuten_dict.get(speler['id'], {}).get(wedstrijd['id'], 0)
                item = QTableWidgetItem(str(minuten) if minuten > 0 else "")
                item.setTextAlignment(Qt.AlignCenter)
                item.setData(Qt.UserRole, (speler['id'], wedstrijd['id']))
                self.table.setItem(row_idx, col_idx, item)
        
        # Resize columns
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Fixed)
        self.table.setColumnWidth(0, 150)
        
        # Als meer dan 8 wedstrijden, gebruik fixed width voor scrolling
        if len(wedstrijden) > 8:
            for i in range(1, len(wedstrijden) + 1):
                self.table.horizontalHeader().setSectionResizeMode(i, QHeaderView.Fixed)
                self.table.setColumnWidth(i, 120)
        else:
            # Bij 8 of minder wedstrijden, stretch de kolommen
            for i in range(1, len(wedstrijden) + 1):
                self.table.horizontalHeader().setSectionResizeMode(i, QHeaderView.Stretch)
        
        # Setup frozen column
        self.table.setup_frozen_column()
        
        # Connect frozen column clicks to same handler
        self.table.connect_frozen_column_click(self.on_cell_clicked)
        
        # Unblock signals
        self.table.blockSignals(False)
    
    def on_cell_clicked(self, row, col):
        """Handle cell click"""
        if col == 0:  # Speler naam column
            item = self.table.item(row, col)
            speler_id = item.data(Qt.UserRole)
            self.signals.speler_clicked.emit(speler_id)
    
    def on_cell_changed(self, row, col):
        """Handle cell edit"""
        if col == 0:  # Skip speler naam column
            return
        
        item = self.table.item(row, col)
        if item:
            speler_id, wedstrijd_id = item.data(Qt.UserRole)
            try:
                minuten = int(item.text()) if item.text() else 0
                self.db.set_speelminuten(speler_id, wedstrijd_id, minuten)
                self.signals.data_updated.emit()
            except ValueError:
                item.setText("")
    
    def add_speler(self):
        """Voeg nieuwe speler toe"""
        dialog = AddSpelerDialog(self)
        if dialog.exec_() == AddSpelerDialog.Accepted:
            naam = dialog.get_naam()
            try:
                speler_id = self.db.add_speler(naam)
                speler = self.db.get_speler(speler_id)
                self.signals.speler_added.emit(speler)
                QMessageBox.information(self, "Succes", f"Speler '{naam}' toegevoegd!")
            except ValueError as e:
                QMessageBox.warning(self, "Fout", str(e))
    
    def add_wedstrijd(self):
        """Voeg nieuwe wedstrijd toe"""
        dialog = AddWedstrijdDialog(self)
        if dialog.exec_() == AddWedstrijdDialog.Accepted:
            data = dialog.get_data()
            wedstrijd_id = self.db.add_wedstrijd(
                data['datum'],
                data['tegenstander'],
                data['locatie']
            )
            wedstrijd = self.db.get_wedstrijd(wedstrijd_id)
            self.signals.wedstrijd_added.emit(wedstrijd)
            QMessageBox.information(self, "Succes", f"Wedstrijd '{data['datum']}' toegevoegd!")


class SpelerDetailsTab(QWidget):
    """Tab voor individuele speler statistieken"""
    def __init__(self, database, signals):
        super().__init__()
        self.db = database
        self.signals = signals
        self.current_speler_id = None
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Speler selectie
        select_layout = QHBoxLayout()
        select_layout.addWidget(QLabel("Selecteer Speler:"))
        
        self.speler_combo = QComboBox()
        self.speler_combo.currentIndexChanged.connect(self.on_speler_changed)
        select_layout.addWidget(self.speler_combo)
        select_layout.addStretch()
        
        layout.addLayout(select_layout)
        
        # Statistics label
        self.stats_label = QLabel()
        self.stats_label.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(self.stats_label)
        
        # Table
        self.table = QTableWidget()
        self.table.setEditTriggers(QAbstractItemView.DoubleClicked)
        layout.addWidget(self.table)
        
        # Connect cell changed signal ONCE
        self.table.cellChanged.connect(self.on_cell_changed)
        
        # Refresh data
        self.refresh_data()
    
    def refresh_data(self):
        """Refresh speler dropdown en data"""
        # Save current selection
        current_text = self.speler_combo.currentText()
        
        # Update dropdown
        self.speler_combo.clear()
        spelers = self.db.get_all_spelers()
        for speler in spelers:
            self.speler_combo.addItem(speler['naam'], speler['id'])
        
        # Restore selection
        if current_text:
            index = self.speler_combo.findText(current_text)
            if index >= 0:
                self.speler_combo.setCurrentIndex(index)
        
        # Update table
        if self.current_speler_id:
            self.load_speler_data(self.current_speler_id)
    
    def select_speler(self, speler_id):
        """Select speler by ID"""
        index = self.speler_combo.findData(speler_id)
        if index >= 0:
            self.speler_combo.setCurrentIndex(index)
    
    def on_speler_changed(self, index):
        """Handle speler selection change"""
        if index >= 0:
            speler_id = self.speler_combo.itemData(index)
            self.current_speler_id = speler_id
            self.load_speler_data(speler_id)
    
    def load_speler_data(self, speler_id):
        """Load data voor specifieke speler"""
        # Block signals tijdens het updaten om recursie te voorkomen
        self.table.blockSignals(True)
        
        # Totalen
        totalen = self.db.get_totaal_statistieken_speler(speler_id)
        self.stats_label.setText(
            f"Totaal: {totalen['totaal_minuten']} min | "
            f"{totalen['totaal_doelpunten']} doelpunten | "
            f"{totalen['totaal_gele_kaarten']} gele kaarten | "
            f"{totalen['totaal_rode_kaarten']} rode kaarten"
        )
        
        # Table setup
        wedstrijden = self.db.get_all_wedstrijden()
        self.table.setRowCount(len(wedstrijden))
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "Datum", "Tegenstander", "Minuten", "Doelpunten", "Gele Kaarten", "Rode Kaarten"
        ])
        
        # Data
        for row_idx, wedstrijd in enumerate(wedstrijden):
            # Datum
            item = QTableWidgetItem(wedstrijd['datum'])
            item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            self.table.setItem(row_idx, 0, item)
            
            # Tegenstander
            item = QTableWidgetItem(wedstrijd.get('tegenstander', ''))
            item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            self.table.setItem(row_idx, 1, item)
            
            # Minuten
            minuten = self.db.get_speelminuten(speler_id, wedstrijd['id'])
            item = QTableWidgetItem(str(minuten) if minuten > 0 else "")
            item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row_idx, 2, item)
            
            # Stats
            stats = self.db.get_statistieken(speler_id, wedstrijd['id'])
            
            # Doelpunten
            item = QTableWidgetItem(str(stats.get('doelpunten', 0)) if stats.get('doelpunten', 0) > 0 else "")
            item.setTextAlignment(Qt.AlignCenter)
            item.setData(Qt.UserRole, ('doelpunten', wedstrijd['id']))
            self.table.setItem(row_idx, 3, item)
            
            # Gele kaarten
            item = QTableWidgetItem(str(stats.get('gele_kaarten', 0)) if stats.get('gele_kaarten', 0) > 0 else "")
            item.setTextAlignment(Qt.AlignCenter)
            item.setData(Qt.UserRole, ('gele_kaarten', wedstrijd['id']))
            self.table.setItem(row_idx, 4, item)
            
            # Rode kaarten
            item = QTableWidgetItem(str(stats.get('rode_kaarten', 0)) if stats.get('rode_kaarten', 0) > 0 else "")
            item.setTextAlignment(Qt.AlignCenter)
            item.setData(Qt.UserRole, ('rode_kaarten', wedstrijd['id']))
            self.table.setItem(row_idx, 5, item)
        
        # Resize columns
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # Unblock signals
        self.table.blockSignals(False)
    
    def on_cell_changed(self, row, col):
        """Handle cell edit voor statistieken"""
        if col < 3:  # Skip datum, tegenstander, minuten
            return
        
        item = self.table.item(row, col)
        if item and self.current_speler_id:
            stat_type, wedstrijd_id = item.data(Qt.UserRole)
            
            try:
                value = int(item.text()) if item.text() else 0
                
                # Haal huidige stats op
                stats = self.db.get_statistieken(self.current_speler_id, wedstrijd_id)
                
                # Update specifieke stat
                if stat_type == 'doelpunten':
                    stats['doelpunten'] = value
                elif stat_type == 'gele_kaarten':
                    stats['gele_kaarten'] = value
                elif stat_type == 'rode_kaarten':
                    stats['rode_kaarten'] = value
                
                # Save
                self.db.set_statistieken(
                    self.current_speler_id,
                    wedstrijd_id,
                    stats.get('doelpunten', 0),
                    stats.get('gele_kaarten', 0),
                    stats.get('rode_kaarten', 0)
                )
                
                # Refresh totalen
                self.load_speler_data(self.current_speler_id)
                self.signals.data_updated.emit()
            except ValueError:
                item.setText("")


class StatistiekenTab(QWidget):
    """Tab voor overall statistieken"""
    def __init__(self, database, signals):
        super().__init__()
        self.db = database
        self.signals = signals
        self.init_ui()
    
    def init_ui(self):
        """Initialiseer UI"""
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Overall statistieken
        layout.addWidget(QLabel("Overall Statistieken per Speler", font=QFont("Arial", 12, QFont.Bold)))
        
        self.overall_table = QTableWidget()
        self.overall_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        layout.addWidget(self.overall_table)
        
        # Wedstrijd statistieken
        layout.addWidget(QLabel("Statistieken per Wedstrijd", font=QFont("Arial", 12, QFont.Bold)))
        
        self.wedstrijd_table = QTableWidget()
        self.wedstrijd_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        layout.addWidget(self.wedstrijd_table)
        
        # Refresh data
        self.refresh_data()
    
    def refresh_data(self):
        """Refresh statistieken"""
        self.load_overall_stats()
        self.load_wedstrijd_stats()
    
    def load_overall_stats(self):
        """Load overall stats per speler"""
        spelers = self.db.get_all_spelers()
        
        self.overall_table.setRowCount(len(spelers))
        self.overall_table.setColumnCount(5)
        self.overall_table.setHorizontalHeaderLabels([
            "Speler", "Totaal Minuten", "Doelpunten", "Gele Kaarten", "Rode Kaarten"
        ])
        
        for row_idx, speler in enumerate(spelers):
            totalen = self.db.get_totaal_statistieken_speler(speler['id'])
            
            # Speler
            item = QTableWidgetItem(speler['naam'])
            item.setFont(QFont("Arial", 10, QFont.Bold))
            self.overall_table.setItem(row_idx, 0, item)
            
            # Stats
            item = QTableWidgetItem(str(totalen['totaal_minuten']))
            item.setTextAlignment(Qt.AlignCenter)
            self.overall_table.setItem(row_idx, 1, item)
            
            item = QTableWidgetItem(str(totalen['totaal_doelpunten']))
            item.setTextAlignment(Qt.AlignCenter)
            self.overall_table.setItem(row_idx, 2, item)
            
            item = QTableWidgetItem(str(totalen['totaal_gele_kaarten']))
            item.setTextAlignment(Qt.AlignCenter)
            self.overall_table.setItem(row_idx, 3, item)
            
            item = QTableWidgetItem(str(totalen['totaal_rode_kaarten']))
            item.setTextAlignment(Qt.AlignCenter)
            self.overall_table.setItem(row_idx, 4, item)
        
        self.overall_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    
    def load_wedstrijd_stats(self):
        """Load stats per wedstrijd"""
        wedstrijden = self.db.get_all_wedstrijden()
        
        self.wedstrijd_table.setRowCount(len(wedstrijden))
        self.wedstrijd_table.setColumnCount(5)
        self.wedstrijd_table.setHorizontalHeaderLabels([
            "Datum", "Tegenstander", "Doelpunten", "Gele Kaarten", "Rode Kaarten"
        ])
        
        for row_idx, wedstrijd in enumerate(wedstrijden):
            stats = self.db.get_statistieken_by_wedstrijd(wedstrijd['id'])
            
            # Datum
            self.wedstrijd_table.setItem(row_idx, 0, QTableWidgetItem(wedstrijd['datum']))
            
            # Tegenstander
            self.wedstrijd_table.setItem(row_idx, 1, QTableWidgetItem(wedstrijd.get('tegenstander', '')))
            
            # Totalen
            totaal_doelpunten = sum(s['doelpunten'] for s in stats)
            totaal_gele = sum(s['gele_kaarten'] for s in stats)
            totaal_rode = sum(s['rode_kaarten'] for s in stats)
            
            item = QTableWidgetItem(str(totaal_doelpunten))
            item.setTextAlignment(Qt.AlignCenter)
            self.wedstrijd_table.setItem(row_idx, 2, item)
            
            item = QTableWidgetItem(str(totaal_gele))
            item.setTextAlignment(Qt.AlignCenter)
            self.wedstrijd_table.setItem(row_idx, 3, item)
            
            item = QTableWidgetItem(str(totaal_rode))
            item.setTextAlignment(Qt.AlignCenter)
            self.wedstrijd_table.setItem(row_idx, 4, item)
        
        self.wedstrijd_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

