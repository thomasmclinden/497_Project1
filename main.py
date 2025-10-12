import tkinter as tk
from tkinter import filedialog, messagebox

from version_control import initialize_repo, commit_file
from automation import backup_files, cleanup_files, bulk_rename
from knn import recommend_files
from utils import simple_input

class FileManagerApp:
    def __init__(self, master):
        self.master = master
        master.title("Smart File Manager")
        self.repo = None

        tk.Button(master, text="Initialize Git Repo", command=self.init_repo).pack(pady=5)
        tk.Button(master, text="Commit File", command=self.commit_file).pack(pady=5)
        tk.Button(master, text="Backup Files", command=self.backup).pack(pady=5)
        tk.Button(master, text="Clean Up Files", command=self.cleanup).pack(pady=5)
        tk.Button(master, text="Bulk Rename Files", command=self.rename).pack(pady=5)
        tk.Button(master, text="Predictive File Recommendations", command=self.recommend).pack(pady=10)

    def init_repo(self):
        path = filedialog.askdirectory(title="Select Folder")
        if path:
            self.repo = initialize_repo(path)

    def commit_file(self):
        if not self.repo:
            messagebox.showwarning("Warning", "Initialize Git repo first.")
            return
        file_path = filedialog.askopenfilename(title="Select File to Commit")
        if file_path:
            commit_file(self.repo, file_path)

    def backup(self):
        source = filedialog.askdirectory(title="Select Source Folder")
        dest = filedialog.askdirectory(title="Select Backup Folder")
        if source and dest:
            backup_files(source, dest)

    def cleanup(self):
        folder = filedialog.askdirectory(title="Select Folder to Clean")
        if folder:
            cleanup_files(folder, days_old=30, extensions_to_remove=[".tmp", ".log"])

    def rename(self):
        folder = filedialog.askdirectory(title="Select Folder to Rename")
        if folder:
            prefix = simple_input("Enter prefix (optional):")
            suffix = simple_input("Enter suffix (optional):")
            bulk_rename(folder, prefix=prefix, suffix=suffix, extension_filter=[".txt"])

    def recommend(self):
        data_file = filedialog.askopenfilename(title="Select Data JSON File")
        if not data_file:
            return
        try:
            hour = int(simple_input("Enter current hour (0-23):", "10"))
            day = int(simple_input("Enter day of week (0=Mon, 6=Sun):", "1"))
            size_kb = int(simple_input("Enter estimated file size (KB):", "400"))
            frequency = int(simple_input("Enter file frequency (e.g., 15):", "15"))
            behavior = [hour, day, size_kb, frequency]
            files = recommend_files(data_file, behavior)
            messagebox.showinfo("Recommendations", "\n".join(files) if files else "No recommendations found.")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for behavior.")


# ====================
# Run the App
# ====================

if __name__ == "__main__":
    root = tk.Tk()
    app = FileManagerApp(root)
    root.geometry("350x420")
    root.mainloop()