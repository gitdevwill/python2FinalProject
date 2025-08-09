import tkinter as tk
import os

folder = r"Python II\Python II Final Project\text"

def create_text():
    try:
        nama_file = f"{entry_nama.get()}.txt"
        if nama_file != "":
            teks = box_teks.get("1.0", tk.END)
            with open(os.path.join(folder, nama_file), "w") as file: #alias
                file.write(teks)
            box_teks.delete("1.0", tk.END)
            read_text() 
    except Exception as e:
        print("Error:", e)

def append_text():
    try:
        nama_file = f"{entry_nama.get()}.txt"
        if nama_file != "":
            teks = box_teks.get("1.0", tk.END)
            with open(os.path.join(folder, nama_file), "a") as file: #alias
                file.write(teks)
            box_teks.delete("1.0", tk.END)
            read_text()
    except Exception as e:
        print("Error:", e)

def read_text():
    try:
        nama_file = f"{entry_nama.get()}.txt"
        if nama_file != "":
            with open(os.path.join(folder, nama_file), "r") as file:
                data = file.read()
                box_tampil.delete("1.0", tk.END)
                box_tampil.insert(tk.END, data)
        else:
            box_tampil.delete("1.0", tk.END)
    except Exception as e:
        print("Error:", e)

def update_text():
    try:
        nama_file = f"{entry_nama.get()}.txt"
        if nama_file != "":
            search = entry_search.get()
            new = entry_update.get()
            with open(os.path.join(folder, nama_file), "r") as file:
                data = file.read()
                data = data.replace(search, new)
            with open(os.path.join(folder, nama_file), "w") as file:
                file.write(data)
            entry_search.delete(0, tk.END)
            entry_update.delete(0, tk.END)
    except Exception as e:
        print("Error:", e)

def delete_file():
    try:
        nama_file = f"{entry_file.get()}.txt"
        if nama_file != "":
            os.remove(os.path.join(folder, nama_file))
            entry_file.delete(0, tk.END)
            box_tampil.delete("1.0", tk.END)
            entry_nama.delete(0, tk.END)
    except Exception as e:
        print("Error:", e)
# Create the main window
root = tk.Tk()
root.title("GUI CRUD")

# Set window dimensions
root.geometry("700x350")
# ---------------Labels and Text Boxes------------------ #
label_nama = tk.Label(root, text="Nama file : ")
label_nama.place(x=30, y=10)

entry_nama = tk.Entry(root)
entry_nama.place(x=100, y=10)
# ------------------------------------------------------ #
label_teks = tk.Label(root, text="Teks : ")
label_teks.place(x=30, y=43)

box_teks = tk.Text(root, width=30, height=7)
box_teks.place(x=30, y=70)
# ------------------------------------------------------ #
label_search = tk.Label(root, text="Search text : ")
label_search.place(x=30, y=195)

entry_search = tk.Entry(root)
entry_search.place(x=30, y=220)
# ------------------------------------------------------ #
label_update = tk.Label(root, text="Update text : ")
label_update.place(x=175, y=195)

entry_update = tk.Entry(root)
entry_update.place(x=175, y=220)
# ------------------------------------------------------ #
label_file = tk.Label(root, text="File : ")
label_file.place(x=30, y= 250)

entry_file = tk.Entry(root)
entry_file.place(x=30, y=275)
# ------------------------------------------------------ #
label_tampil = tk.Label(root, text="Tampil : ")
label_tampil.place(x=365, y=43)

box_tampil = tk.Text(root, width=30, height =7)
box_tampil.place(x=365, y=70)

# ----------------------Buttons 🙂----------------------- #
create_button = tk.Button(root, text="Create", command=create_text)
create_button.place(x=290, y=70)

append_button = tk.Button(root, text="Append", command=append_text)
append_button.place(x=290, y=110)

update_button = tk.Button(root, text="Update", command=update_text)
update_button.place(x=310, y=216)

delete_button = tk.Button(root, text="Delete", command=delete_file)
delete_button.place(x=165, y=271)

read_button = tk.Button(root, text="Read", command=read_text)
read_button.place(x=625, y=70)
root.mainloop()