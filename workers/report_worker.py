"""
Worker thread for generating project report without freezing UI
"""

import os
from pathlib import Path
from PyQt6.QtCore import QThread, pyqtSignal

class ReportWorker(QThread):
    """
    Worker thread that handles report generation in background
    """
    
    # Signals for communicating with UI
    progress_updated = pyqtSignal(int)      # Progress percentage (0-100)
    status_updated = pyqtSignal(str)        # Status message
    finished_signal = pyqtSignal(bool, str) # (success, message)
    
    def __init__(self, source_folder, output_file):
        super().__init__()
        self.source_folder = source_folder
        self.output_file = output_file
        self.is_cancelled = False
        
    def cancel(self):
        """Cancel the ongoing operation"""
        self.is_cancelled = True
    
    def get_file_language(self, file_path):
        """Detect programming language based on file extension"""
        ext_map = {
            '.py': 'Python', '.js': 'JavaScript', '.html': 'HTML', 
            '.css': 'CSS', '.cpp': 'C++', '.c': 'C', '.java': 'Java',
            '.php': 'PHP', '.rb': 'Ruby', '.go': 'Go', '.rs': 'Rust',
            '.ts': 'TypeScript', '.jsx': 'React JSX', '.tsx': 'React TSX',
            '.json': 'JSON', '.xml': 'XML', '.md': 'Markdown',
            '.sql': 'SQL', '.sh': 'Bash', '.txt': 'Text',
            '.cs': 'C#', '.kt': 'Kotlin', '.swift': 'Swift',
        }
        return ext_map.get(file_path.suffix.lower(), 'Unknown')
    
    def should_skip(self, path):
        """Check if file/folder should be ignored"""
        skip_folders = {
            '__pycache__', '.git', 'node_modules', '.venv', 'venv',
            '.idea', '.vscode', 'dist', 'build', '.pytest_cache'
        }
        
        # Check folders to skip
        parts = Path(path).parts
        for part in parts:
            if part in skip_folders:
                return True
        
        # Skip binary files
        skip_extensions = {'.pyc', '.pyo', '.exe', '.dll', '.so', 
                          '.png', '.jpg', '.jpeg', '.gif', '.bmp',
                          '.zip', '.tar', '.gz', '.rar', '.pdf'}
        
        if Path(path).suffix.lower() in skip_extensions:
            return True
            
        return False
    
    def collect_files(self):
        """Collect all files from source folder recursively"""
        all_files = []
        self.status_updated.emit("Scanning project folder...")
        
        for root, dirs, files in os.walk(self.source_folder):
            if self.is_cancelled:
                return []
                
            # Filter folders to skip
            dirs[:] = [d for d in dirs if not self.should_skip(os.path.join(root, d))]
            
            for file in files:
                if self.is_cancelled:
                    return []
                    
                file_path = Path(root) / file
                if not self.should_skip(file_path):
                    all_files.append(file_path)
                    
        return all_files
    
    def read_file_content(self, file_path):
        """Read and return file content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                return True, content
        except UnicodeDecodeError:
            return False, "[Binary file - content not displayable]"
        except PermissionError:
            return False, "[Permission denied - cannot read file]"
        except Exception as e:
            return False, f"[Error reading file: {str(e)}]"
    
    def run(self):
        """Main worker thread execution"""
        try:
            # Step 1: Collect all files
            all_files = self.collect_files()
            
            if not all_files:
                self.finished_signal.emit(False, "No files found in the selected folder!")
                return
            
            if self.is_cancelled:
                return
            
            total_files = len(all_files)
            self.status_updated.emit(f"Found {total_files} files to process")
            
            # Step 2: Generate report
            report_lines = []
            
            # Report header
            report_lines.append("=" * 100)
            report_lines.append(f"PROJECT REPORT: {Path(self.source_folder).name}")
            report_lines.append(f"Path: {self.source_folder}")
            report_lines.append(f"Total Files: {total_files}")
            report_lines.append("=" * 100)
            report_lines.append("")
            
            # Process each file
            for idx, file_path in enumerate(all_files):
                if self.is_cancelled:
                    return
                
                # Update progress
                progress = int((idx + 1) / total_files * 100)
                self.progress_updated.emit(progress)
                self.status_updated.emit(f"Processing: {file_path.name} ({idx+1}/{total_files})")
                
                # Get relative path
                try:
                    rel_path = file_path.relative_to(self.source_folder)
                except:
                    rel_path = file_path.name
                
                # Get language
                language = self.get_file_language(file_path)
                file_size = file_path.stat().st_size
                
                # File header
                report_lines.append("=" * 100)
                report_lines.append(f"FILE: {rel_path}")
                report_lines.append(f"Language: {language}")
                report_lines.append(f"Size: {file_size:,} bytes")
                report_lines.append("=" * 100)
                report_lines.append("")
                
                # Read and add file content
                success, content = self.read_file_content(file_path)
                
                if success:
                    if content and content.strip():
                        lines = content.split('\n')
                        for line_num, line in enumerate(lines, 1):
                            report_lines.append(f"{line_num:4} | {line}")
                    else:
                        report_lines.append("(File is empty)")
                else:
                    report_lines.append(content)  # content is error message
                
                report_lines.append("")
                report_lines.append("")
            
            if self.is_cancelled:
                return
            
            # Step 3: Save to file
            self.status_updated.emit("Saving report...")
            with open(self.output_file, 'w', encoding='utf-8') as f:
                f.write('\n'.join(report_lines))
            
            # Step 4: Success
            self.finished_signal.emit(True, self.output_file)
            
        except Exception as e:
            self.finished_signal.emit(False, f"Error: {str(e)}")