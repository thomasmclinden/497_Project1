import os
from git import Repo, GitCommandError
from tkinter import messagebox

def initialize_repo(repo_path):
    if not os.path.exists(os.path.join(repo_path, ".git")):
        repo = Repo.init(repo_path)
        messagebox.showinfo("Git Init", f"Initialized at {repo_path}")
    else:
        repo = Repo(repo_path)
        messagebox.showinfo("Git Init", f"Repo already exists at {repo_path}")
    return repo

def commit_file(repo, file_path, message="Update file"):
    try:
        repo.index.add([file_path])
        repo.index.commit(message)
        messagebox.showinfo("Commit", f"Committed {os.path.basename(file_path)}")
    except GitCommandError as e:
        messagebox.showerror("Git Error", str(e))


def get_file_history(repo, file_path):
    """Return a list of commit messages for a file."""
    commits = list(repo.iter_commits(paths=file_path))
    history = [(c.hexsha[:7], c.message.strip(), c.committed_datetime) for c in commits]
    return history

def rollback_file(repo, file_path, commit_hash):
    """Rollback the file to a previous commit."""
    try:
        repo.git.checkout(commit_hash, file_path)
        print(f"Rolled back '{file_path}' to commit: {commit_hash}")
    except GitCommandError as e:
        print(f"Error during rollback: {e}")
