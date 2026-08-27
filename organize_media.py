#!/usr/bin/env python3
"""
Media Archive Automation
Organizes wedding footage into structured folders by date and event type.
"""

import os
import shutil
from datetime import datetime

def organize_media(source_dir, dest_dir):
    """Organize media files into YYYY/MM-DD_EventType structure."""
    for filename in os.listdir(source_dir):
        if filename.lower().endswith(('.mp4', '.mov', '.mxf', '.avi')):
            creation_time = os.path.getctime(os.path.join(source_dir, filename))
            date_folder = datetime.fromtimestamp(creation_time).strftime('%Y/%m-%d_Wedding')
            
            target_path = os.path.join(dest_dir, date_folder)
            os.makedirs(target_path, exist_ok=True)
            shutil.copy2(os.path.join(source_dir, filename), target_path)
            print(f"Copied {filename} -> {target_path}")

if __name__ == "__main__":
    organize_media("/path/to/raw/footage", "/path/to/archive")
