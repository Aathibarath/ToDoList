# ToDo List with SQLite - main.py
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import sqlite3
import os

DB = "todo.db"
conn = sqlite3.connect(DB)
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    done INTEGER DEFAULT 0
)""")
conn.commit()

def add_task():
    title = entry.get().strip()
    if not title:
        messagebox.showwarning("Input", "Enter task title")
        return
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    entry.delete(0, tk.END)
    refresh()

def toggle_done():
    sel = table.focus()
    if not sel:
        messagebox.showwarning("Select", "Select a task")
        return
    vals = table.item(sel, 'values')
    tid, _, done = int(vals[0]), vals[1], int(vals[2])
    new = 0 if done else 1
    cursor.execute("UPDATE tasks SET done=? WHERE id=?", (new, tid))
    conn.commit()
    refresh()

def delete_task():
    sel = table.focus()
    if not sel:
        messagebox.showwarning("Select", "Select a task")
        return
    vals = table.item(sel, 'values')
    tid = int(vals[0])
    cursor.execute("DELETE FROM tasks WHERE id=?", (tid,))
    conn.commit()
    refresh()

def refresh():
    for r in table.get_children():
        table.delete(r)
    rows = cursor.execute("SELECT id, title, done FROM tasks ORDER BY id DESC").fetchall()
    for r in rows:
        table.insert('', tk.END, values=(r[0], r[1], r[2]))

root = tk.Tk()
root.title("To-Do List")

frame = tk.Frame(root)
frame.pack(padx=10, pady=8)

entry = tk.Entry(frame, width=40)
entry.grid(row=0, column=0, padx=5)
tk.Button(frame, text="Add", command=add_task).grid(row=0, column=1)

table = ttk.Treeview(root, columns=("ID","Title","Done"), show="headings", height=10)
table.heading("ID", text="ID")
table.heading("Title", text="Title")
table.heading("Done", text="Done")
table.column("ID", width=40)
table.column("Title", width=300)
table.column("Done", width=60)
table.pack(padx=10, pady=10)

btns = tk.Frame(root)
btns.pack()
tk.Button(btns, text="Toggle Done", command=toggle_done).grid(row=0, column=0, padx=5)
tk.Button(btns, text="Delete", command=delete_task).grid(row=0, column=1, padx=5)
tk.Button(btns, text="Refresh", command=refresh).grid(row=0, column=2, padx=5)

refresh()
root.mainloop()
