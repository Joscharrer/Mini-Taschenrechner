import tkinter as tk
from tkinter import ttk

def calculate(op=None):
    """Führt eine Berechnung durch, basierend auf dem gewählten Operator."""
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        current_op = op or last_op.get()

        if not current_op:
            result.set("Bitte Operator wählen")
            return

        if current_op == '+':
            res = a + b
        elif current_op == '-':
            res = a - b
        elif current_op == '*':
            res = a * b
        elif current_op == '/':
            res = "Fehler: ÷0" if b == 0 else a / b
        else:
            res = "Ungültiger Operator"

        result.set(res)
        last_op.set(current_op)

    except ValueError:
        result.set("Ungültige Eingabe")

def clear_fields():
    """Leert Eingaben und Ergebnis."""
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    result.set("")
    last_op.set("")
    entry_a.focus()

# --- Hauptfenster ---
root = tk.Tk()
root.title("🧮 Mini-Rechner")
root.resizable(False, False)  # Benutzer kann Größe nicht ändern
# Kein geometry() -> Fenster passt sich automatisch an Inhalt an

# --- Style ---
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11), padding=6)
style.configure("TLabel", font=("Segoe UI", 11))

# --- Variablen ---
result = tk.StringVar()
last_op = tk.StringVar()

# --- Eingabefelder ---
frame_input = ttk.Frame(root, padding=10)
frame_input.pack(fill="x")

ttk.Label(frame_input, text="Zahl A:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_a = ttk.Entry(frame_input, width=12, justify='right')
entry_a.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame_input, text="Zahl B:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_b = ttk.Entry(frame_input, width=12, justify='right')
entry_b.grid(row=1, column=1, padx=5, pady=5)

# --- Ergebnis ---
frame_result = ttk.Frame(root, padding=10)
frame_result.pack(fill="x")

ttk.Label(frame_result, text="Ergebnis:").pack(anchor="w")
ttk.Label(frame_result, textvariable=result,
          font=("Segoe UI", 14, "bold"),
          foreground="blue").pack(anchor="center", pady=5)

# --- Buttons ---
frame_buttons = ttk.Frame(root, padding=10)
frame_buttons.pack(fill="x")

operators = ['+', '-', '*', '/']
for i, op in enumerate(operators):
    ttk.Button(frame_buttons, text=op, width=5,
               command=lambda o=op: calculate(o)).grid(row=0, column=i, padx=5, pady=5)

ttk.Button(frame_buttons, text="C", width=5,
           command=clear_fields).grid(row=1, column=0, padx=5, pady=5, columnspan=2)

ttk.Button(frame_buttons, text="=", width=12,
           command=lambda: calculate(last_op.get())).grid(row=1, column=2, padx=5, pady=5, columnspan=2)

# --- Enter-Taste ---
root.bind('<Return>', lambda event: calculate(last_op.get()))

# --- Startzustand ---
entry_a.focus()

# Fenstergröße an Inhalt anpassen
root.update_idletasks()
root.minsize(root.winfo_width(), root.winfo_height())

root.mainloop()

