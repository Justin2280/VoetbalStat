"""
VoetbalStat - Voetbal Statistieken Applicatie
Main entry point voor de applicatie

Copyright © 2025 Justin de Weert. Alle rechten voorbehouden.
"""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt

from database import Database
from excel_handler import ExcelHandler
from main_window import MainWindow
from dialogs import SeasonNameDialog
from version import __version__, __author__, __copyright__, __app_name__


def main():
    """Main applicatie functie"""
    # High DPI support
    if hasattr(Qt, 'AA_EnableHighDpiScaling'):
        QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    if hasattr(Qt, 'AA_UseHighDpiPixmaps'):
        QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Creëer applicatie
    app = QApplication(sys.argv)
    app.setApplicationName(__app_name__)
    app.setOrganizationName(__author__)
    app.setApplicationVersion(__version__)
    
    # Ensure exports directory exists
    os.makedirs("exports", exist_ok=True)
    
    # Initialiseer database
    db = Database("voetbalstat.db")
    
    # Check of dit de eerste keer is - vraag om seizoensnaam
    if db.is_first_run():
        dialog = SeasonNameDialog()
        if dialog.exec_() == SeasonNameDialog.Accepted:
            season_name = dialog.get_season_name()
            db.set_season_name(season_name)
        else:
            # Gebruiker heeft geannuleerd, sluit applicatie
            db.close()
            sys.exit(0)
    
    # Initialiseer Excel handler
    excel_handler = ExcelHandler(db)
    
    # Creëer en toon main window
    window = MainWindow(db, excel_handler)
    window.show()
    
    # Start event loop
    exit_code = app.exec_()
    
    # Cleanup
    db.close()
    
    sys.exit(exit_code)


if __name__ == "__main__":
    main()


