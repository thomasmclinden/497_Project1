import tkinter as tk

def simple_input(prompt, default=""):
    popup = tk.Toplevel()
    popup.title("Input")
    tk.Label(popup, text=prompt).pack(pady=5)
    entry = tk.Entry(popup)
    entry.insert(0, default)
    entry.pack(padx=10, pady=5)
    result = []

    def submit():
        result.append(entry.get())
        popup.destroy()

    tk.Button(popup, text="Submit", command=submit).pack(pady=5)
    popup.wait_window()
    return result[0] if result else ""
