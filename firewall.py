import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import os
from datetime import datetime

FILE_NAME = "firewall_rules.csv"

if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Time", "Action", "Target"])

root = tk.Tk()
root.title("Personal Firewall")
root.geometry("1100x650")
root.configure(bg="#1b1b1b")

style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview",
    background="#202020",
    foreground="white",
    fieldbackground="#202020",
    rowheight=28
)

style.configure(
    "Treeview.Heading",
    background="#00ff99",
    foreground="black",
    font=("Arial",11,"bold")
)

title = tk.Label(
    root,
    text="PERSONAL FIREWALL",
    bg="#1b1b1b",
    fg="#00ff99",
    font=("Arial",24,"bold")
)
title.pack(pady=15)

frame = tk.Frame(root,bg="#1b1b1b")
frame.pack()

tk.Label(
    frame,
    text="IP Address / Port",
    bg="#1b1b1b",
    fg="white",
    font=("Arial",11)
).grid(row=0,column=0,padx=10)

entry = tk.Entry(frame,width=35,font=("Arial",12))
entry.grid(row=0,column=1,padx=10)

search_entry = tk.Entry(frame,width=25,font=("Arial",12))
search_entry.grid(row=0,column=2,padx=10)

columns=("Time","Action","Target")

table=ttk.Treeview(root,columns=columns,show="headings",height=15)

for col in columns:
    table.heading(col,text=col)
    table.column(col,width=250)

table.pack(pady=20)

counter=tk.Label(
    root,
    text="Total Rules : 0",
    bg="#1b1b1b",
    fg="#00ff99",
    font=("Arial",13,"bold")
)
counter.pack()
def load_rules():
    table.delete(*table.get_children())

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            reader=csv.reader(file)
            next(reader)

            count=0

            for row in reader:
                table.insert("",tk.END,values=row)
                count+=1

            counter.config(text=f"Total Rules : {count}")


def save_rule(action):

    target=entry.get().strip()

    if target=="":
        messagebox.showwarning("Warning","Enter IP Address or Port")
        return

    time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME,"a",newline="") as file:
        writer=csv.writer(file)
        writer.writerow([time,action,target])

    entry.delete(0,tk.END)

    load_rules()

    messagebox.showinfo("Success",f"{action} rule added successfully.")


def allow():
    save_rule("ALLOW")


def block():
    save_rule("BLOCK")


def delete_rule():

    selected=table.selection()

    if not selected:
        messagebox.showwarning("Warning","Select any rule.")
        return

    values=table.item(selected[0])["values"]

    rows=[]

    with open(FILE_NAME,"r") as file:
        reader=csv.reader(file)

        for row in reader:

            if row!=list(map(str,values)):
                rows.append(row)

    with open(FILE_NAME,"w",newline="") as file:
        writer=csv.writer(file)
        writer.writerows(rows)

    load_rules()


def clear_rules():

    if messagebox.askyesno("Confirm","Delete all rules?"):

        with open(FILE_NAME,"w",newline="") as file:
            writer=csv.writer(file)
            writer.writerow(["Time","Action","Target"])

        load_rules()


def search():

    keyword=search_entry.get().lower()

    table.delete(*table.get_children())

    with open(FILE_NAME,"r") as file:

        reader=csv.reader(file)

        next(reader)

        count=0

        for row in reader:

            if keyword in " ".join(row).lower():
                table.insert("",tk.END,values=row)
                count+=1

    counter.config(text=f"Total Rules : {count}")


def export_csv():

    filename=filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files","*.csv")]
    )

    if filename:
        import shutil
        shutil.copy(FILE_NAME,filename)
        messagebox.showinfo("Done","CSV Exported Successfully")


button_frame=tk.Frame(root,bg="#1b1b1b")
button_frame.pack()

tk.Button(button_frame,text="ALLOW",bg="green",fg="white",width=12,command=allow).grid(row=0,column=0,padx=5)

tk.Button(button_frame,text="BLOCK",bg="red",fg="white",width=12,command=block).grid(row=0,column=1,padx=5)

tk.Button(button_frame,text="DELETE",bg="orange",fg="black",width=12,command=delete_rule).grid(row=0,column=2,padx=5)

tk.Button(button_frame,text="CLEAR ALL",bg="purple",fg="white",width=12,command=clear_rules).grid(row=0,column=3,padx=5)

tk.Button(button_frame,text="SEARCH",bg="blue",fg="white",width=12,command=search).grid(row=0,column=4,padx=5)

tk.Button(button_frame,text="EXPORT CSV",bg="#00aa99",fg="white",width=12,command=export_csv).grid(row=0,column=5,padx=5)

load_rules()

root.mainloop()