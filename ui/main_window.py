"""
Main application window - Step 3
Folder selection + Output file selection
"""

import sys
import os
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QFileDialog, QLineEdit,
                             QGroupBox, QMessageBox, QTextEdit)
from PyQt6.QtCore import Qt
from utils.helpers import get_timestamp

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        
        # Variables
        self.selected_folder = ""
        self.selected_output = ""
        
        # Setup UI
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Compression for analysis")
        self.setGeometry(300, 200, 900, 600)
        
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
            QPushButton:disabled {
                background-color: #6c757d;
            }
            QPushButton#startBtn {
                background-color: #28a745;
                font-size: 14px;
                padding: 10px 20px;
            }
            QPushButton#startBtn:hover {
                background-color: #218838;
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
            QTextEdit {
                border: 1px solid #dee2e6;
                border-radius: 5px;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 11px;
                background-color: #fefefe;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_label = QLabel("📁 Compression for analysis")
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
        
        # Output file section (NEW)
        layout.addWidget(self.create_output_file_section())
        
        # Status label
        self.status_label = QLabel("⏳ Select folder and output location")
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
        
        # Start button
        self.start_btn = QPushButton("🚀 Generate Report")
        self.start_btn.setObjectName("startBtn")
        self.start_btn.clicked.connect(self.start_generation)
        self.start_btn.setEnabled(False)
        layout.addWidget(self.start_btn)
        
        # Output display (NEW)
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("Report output will appear here...")
        layout.addWidget(self.output_text)
    
    def create_source_folder_section(self):
        """Create source folder selection section"""
        folder_group = QGroupBox("📂 Step 1: Select Source Folder")
        folder_layout = QVBoxLayout()
        
        self.folder_path_edit = QLineEdit()
        self.folder_path_edit.setPlaceholderText("No folder selected...")
        self.folder_path_edit.setReadOnly(True)
        
        browse_button = QPushButton("Browse Folder")
        browse_button.clicked.connect(self.select_source_folder)
        
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(browse_button)
        
        folder_layout.addWidget(self.folder_path_edit)
        folder_layout.addLayout(button_layout)
        folder_group.setLayout(folder_layout)
        
        return folder_group
    
    def create_output_file_section(self):
        """Create output file selection section"""
        output_group = QGroupBox("💾 Step 2: Select Output File")
        output_layout = QVBoxLayout()
        
        self.output_path_edit = QLineEdit()
        self.output_path_edit.setPlaceholderText("No output location selected...")
        self.output_path_edit.setReadOnly(True)
        
        # Filename input section
        filename_layout = QHBoxLayout()
        filename_layout.addWidget(QLabel("Filename:"))
        
        self.filename_edit = QLineEdit()
        self.filename_edit.setPlaceholderText("Enter filename")
        self.filename_edit.setText("project_report")
        self.filename_edit.textChanged.connect(self.on_filename_changed)
        
        filename_layout.addWidget(self.filename_edit)
        filename_layout.addWidget(QLabel(".txt"))
        filename_layout.addStretch()
        
        # Browse button
        output_btn_layout = QHBoxLayout()
        browse_output_btn = QPushButton("Browse Location")
        browse_output_btn.clicked.connect(self.select_output_location)
        
        output_btn_layout.addStretch()
        output_btn_layout.addWidget(browse_output_btn)
        
        output_layout.addWidget(self.output_path_edit)
        output_layout.addLayout(filename_layout)
        output_layout.addLayout(output_btn_layout)
        output_group.setLayout(output_layout)
        
        return output_group
    
    def select_source_folder(self):
        """Open dialog to select source folder"""
        folder = QFileDialog.getExistingDirectory(
            self, 
            "Select Project Folder",
            "",
            QFileDialog.Option.ShowDirsOnly
        )
        
        if folder:
            self.selected_folder = folder
            self.folder_path_edit.setText(folder)
            self.output_text.append(f"✅ Project folder selected: {folder}")
            self.check_ready()
    
    def select_output_location(self):
        """Open dialog to select output file location"""
        custom_name = self.filename_edit.text().strip()
        if not custom_name:
            custom_name = "project_report"
        
        # Add timestamp for uniqueness
        timestamp = get_timestamp()
        default_name = f"{custom_name}_{timestamp}.txt"
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, 
            "Save Report", 
            default_name, 
            "Text Files (*.txt)"
        )
        
        if file_path:
            self.selected_output = file_path
            self.output_path_edit.setText(file_path)
            self.output_text.append(f"✅ Output file: {file_path}")
            self.check_ready()
    
    def on_filename_changed(self):
        """Handle filename change - clear output path if filename changes"""
        if self.selected_output:
            self.selected_output = ""
            self.output_path_edit.clear()
            self.output_text.append("⚠️ Filename changed, please select output location again")
            self.check_ready()
    
    def check_ready(self):
        """Check if all requirements are met to start generation"""
        if self.selected_folder and self.selected_output:
            self.start_btn.setEnabled(True)
            self.status_label.setText("✅ Ready to generate report!")
            self.status_label.setStyleSheet("""
                QLabel { 
                    padding: 10px; 
                    font-weight: bold; 
                    background-color: #d4edda; 
                    border-radius: 5px;
                    color: #155724;
                }
            """)
            self.output_text.append("✅ All set! Click 'Generate Report' to start")
        else:
            self.start_btn.setEnabled(False)
            if not self.selected_folder:
                msg = "Select a source folder"
            else:
                msg = "Select output location"
            self.status_label.setText(f"⏳ {msg}")
            self.status_label.setStyleSheet("""
                QLabel { 
                    padding: 10px; 
                    font-weight: bold; 
                    background-color: #e9ecef; 
                    border-radius: 5px;
                    color: #495057;
                }
            """)
    
    def start_generation(self):
        """Start report generation (placeholder for now)"""
        if not self.selected_folder or not self.selected_output:
            QMessageBox.warning(self, "Warning", "Please select both source folder and output file!")
            return
        
        # For now, just show a message
        self.output_text.clear()
        self.output_text.append("🚀 Starting report generation...")
        self.output_text.append(f"Source: {self.selected_folder}")
        self.output_text.append(f"Output: {self.selected_output}")
        self.output_text.append("")
        self.output_text.append("⏳ Processing files... (This will be implemented in next step)")
        
        QMessageBox.information(
            self, 
            "Info", 
            f"Report generation started!\n\n"
            f"Source: {self.selected_folder}\n"
            f"Output: {self.selected_output}\n\n"
            f"Full implementation coming in next step!"
        )


