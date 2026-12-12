import tkinter as tk
from tkinter import filedialog, messagebox


root = tk.Tk()
root.title("Untitled - Text Editor")
root.geometry("800x600")

current_file = None

text = tk.Text(root, undo=True, wrap="word", font=("Arial", 12))
scrollbar = tk.Scrollbar(root, command=text.yview)
text.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
text.pack(side="left", fill="both", expand=True)


def update_title():
    if current_file:
        root.title(f"{current_file} - Text Editor")
    else:
        root.title("Untitled - Text Editor")


def new_file():
    global current_file
    text.delete("1.0", tk.END)
    current_file = None
    update_title()


def open_file():
    global current_file
    path = filedialog.askopenfilename(
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if not path:
        return

    try:
        with open(path, "r", encoding="utf-8") as file:
            contents = file.read()
    except (OSError, UnicodeError) as error:
        messagebox.showerror("Open File", f"Could not open the file:\n{error}")
        return

    text.delete("1.0", tk.END)
    text.insert("1.0", contents)
    current_file = path
    update_title()


def save_file():
    if current_file is None:
        save_as()
        return

    try:
        with open(current_file, "w", encoding="utf-8") as file:
            file.write(text.get("1.0", "end-1c"))
    except (OSError, UnicodeError) as error:
        messagebox.showerror("Save File", f"Could not save the file:\n{error}")


def save_as():
    global current_file
    path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if not path:
        return

    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text.get("1.0", "end-1c"))
    except (OSError, UnicodeError) as error:
        messagebox.showerror("Save File", f"Could not save the file:\n{error}")
        return

    current_file = path
    update_title()


def select_all(event=None):
    text.tag_add("sel", "1.0", "end-1c")
    return "break"


menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=False)
file_menu.add_command(label="New", command=new_file, accelerator="Cmd+N")
file_menu.add_command(label="Open", command=open_file, accelerator="Cmd+O")
file_menu.add_command(label="Save", command=save_file, accelerator="Cmd+S")
file_menu.add_command(label="Save As", command=save_as)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

edit_menu = tk.Menu(menu_bar, tearoff=False)
edit_menu.add_command(label="Select All", command=select_all, accelerator="Cmd+A")
menu_bar.add_cascade(label="Edit", menu=edit_menu)

root.config(menu=menu_bar)
root.bind("<Command-n>", lambda event: new_file())
root.bind("<Command-o>", lambda event: open_file())
root.bind("<Command-s>", lambda event: save_file())
root.bind("<Command-a>", select_all)

root.mainloop()
