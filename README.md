## 📝 Project Report Generator - Compression for analysis

### **What is it?**
A Python desktop app that scans any project folder and generates a complete text report containing all file contents with their paths, programming languages, and line numbers.

### **How it works:**
1. Select project folder
2. Choose output filename & location
3. Click "Generate Report"
4. App creates a `.txt` file with all code from every file

### **Key Features:**
- ✅ Scans folders recursively
- ✅ Detects 30+ programming languages
- ✅ Shows line numbers for each file
- ✅ No UI freezing (background thread)
- ✅ Progress bar with cancel option
- ✅ Skips binary files & cache folders

### **Tech Stack:**
- Python 3.8+
- PyQt6 (GUI)
- QThread (Background processing)

### **Output Example:**
```
FILE: src/main.py
Language: Python
========================================
   1 | print("Hello World")
   2 | 
   3 | def main():
```

### **Install & Run:**
```bash
pip install PyQt6
python main.py
```

**Perfect for:** Code documentation, code reviews, portfolio creation, and project backups. 🚀
