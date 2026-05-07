"""
Project Report Generator - Main Entry Point
Step 2: Folder selection with modular structure
"""

import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
from ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    font = QFont("Segoe UI", 9)
    app.setFont(font)
    app.setStyle('Fusion')
    window = MainWindow()
    window.setWindowTitle("CFA")
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()