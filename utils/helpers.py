"""
Helper utility functions
"""

from datetime import datetime

def get_timestamp():
    """
    Get current timestamp as string for unique filenames
    
    Returns:
        str: Formatted timestamp (YYYYMMDD_HHMMSS)
    """
    return datetime.now().strftime('%Y%m%d_%H%M%S')

def get_formatted_date():
    """
    Get formatted current date
    
    Returns:
        str: Formatted date (YYYY-MM-DD HH:MM:SS)
    """
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')