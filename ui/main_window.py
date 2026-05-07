"""
Main application window - Step 2
Folder selection functionality
"""

import sys
import os
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QFileDialog, QLineEdit,
                             QGroupBox, QMessageBox)
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        
        # Variable to store selected folder
        self.selected_folder = ""
        
        # Setup UI
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Project Report Generator")
        self.setGeometry(400, 200, 800, 500)
        
        # Set modern style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #dee2e6;
                border-radius: 8px;
                margin-top: 12px;
                padding-top: 12px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px;
                color: #495057;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QLineEdit {
                padding: 8px;
                border: 1px solid #ced4da;
                border-radius: 5px;
                font-size: 11px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border-color: #007bff;
                outline: none;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_label = QLabel("📁 Project Report Generator")
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_label.setStyleSheet("""
            font-size: 22px; 
            font-weight: bold; 
            padding: 15px;
            color: #2c3e50;
        """)
        layout.addWidget(header_label)
        
        # Source folder section
        layout.addWidget(self.create_source_folder_section())
        
        # Status label
        self.status_label = QLabel("✅ Ready - Select a project folder")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("""
            QLabel { 
                padding: 10px; 
                font-weight: bold; 
                background-color: #e9ecef; 
                border-radius: 5px;
                color: #495057;
            }
        """)
        layout.addWidget(self.status_label)
        
        # Add stretch to push everything to top
        layout.addStretch()
    
    def create_source_folder_section(self):
        """Create source folder selection section"""
        folder_group = QGroupBox("Select Project Folder")
        folder_layout = QVBoxLayout()
        
        # Line edit to show selected path
        self.folder_path_edit = QLineEdit()
        self.folder_path_edit.setPlaceholderText("No folder selected...")
        self.folder_path_edit.setReadOnly(True)
        
        # Browse button
        browse_button = QPushButton("📂 Browse Folder")
        browse_button.clicked.connect(self.select_folder)
        
        # Button layout (to put button on the right side)
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(browse_button)
        
        folder_layout.addWidget(self.folder_path_edit)
        folder_layout.addLayout(button_layout)
        folder_group.setLayout(folder_layout)
        
        return folder_group
    
    def select_folder(self):
        """Open folder selection dialog"""
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Project Folder",
            "",
            QFileDialog.Option.ShowDirsOnly
        )
        
        if folder:
            self.selected_folder = folder
            self.folder_path_edit.setText(folder)
            
            # Update status
            self.status_label.setText(f"✅ Folder selected: {os.path.basename(folder)}")
            self.status_label.setStyleSheet("""
                QLabel { 
                    padding: 10px; 
                    font-weight: bold; 
                    background-color: #d4edda; 
                    border-radius: 5px;
                    color: #155724;
                }
            """)
            
            # Show success message
            QMessageBox.information(
                self, 
                "Success", 
                f"Folder selected successfully!\n\nPath: {folder}"
            )
        else:
            self.status_label.setText("⚠️ No folder selected")
            self.status_label.setStyleSheet("""
                QLabel { 
                    padding: 10px; 
                    font-weight: bold; 
                    background-color: #f8d7da; 
                    border-radius: 5px;
                    color: #721c24;
                }
            """)