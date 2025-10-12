import os
import shutil
import time
from datetime import datetime
from tkinter import messagebox

def backup_files(source_dir, backup_dir):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(backup_dir, f"backup_{timestamp}")
    os.makedirs(backup_path, exist_ok=True)
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        if os.path.isfile(file_path):
            shutil.copy2(file_path, backup_path)
    messagebox.showinfo("Backup", f"Backup done at: {backup_path}")

def cleanup_files(directory, days_old=30, extensions_to_remove=None):
    now = time.time()
    cutoff = now - days_old * 86400
    removed = []
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        if os.path.isfile(file_path):
            if os.path.getmtime(file_path) < cutoff or (
                extensions_to_remove and filename.endswith(tuple(extensions_to_remove))
            ):
                os.remove(file_path)
                removed.append(filename)
    messagebox.showinfo("Cleanup", f"Removed: {removed or 'None'}")

def bulk_rename(directory, prefix="", suffix="", extension_filter=None):
    renamed = []
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        if os.path.isfile(file_path):
            name, ext = os.path.splitext(filename)
            if extension_filter and ext not in extension_filter:
                continue
            new_name = f"{prefix}{name}{suffix}{ext}"
            os.rename(file_path, os.path.join(directory, new_name))
            renamed.append((filename, new_name))
    msg = "\n".join([f"{old} → {new}" for old, new in renamed]) if renamed else "No files renamed."
    messagebox.showinfo("Rename", msg)
