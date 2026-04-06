import tkinter
from pathlib import Path
import shutil
from tkinter import *
from tkinter import filedialog
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.dialogs import Messagebox

# File extension dictionary
categories = {
    "Documents" : [".pdf", ".pdf" , ".doc" , ".docx" , ".odt" , ".rtf" , ".txt" , ".md" , ".tex" , ".xls" , ".xlsx" , ".ods" , ".csv", ".ppt", ".pptx", ".odp"] ,
    "Videos" : [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio" : [".mp3", ".wav", ".ogg", ".flac", ".aac", ".m4a", ".wma"],
    "Compressed" : [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Games" : [".iso", ".pak", ".wad", ".rom",".jar"],
    "Loaders" : [".exe", ".msi", ".bat", ".apk", ".dmg"],
    "Pics" : [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp", ".svg", ".heic", ".glb"],
    "Rainmeter" : [".rmskin"],
    "OpenVPN" : [".ovpn"]
}

# Create a window
win = ttk.Window(themename='morph')
win.geometry('500x400')

folderpath = tkinter.StringVar()

stats = {category: 0 for category in categories}
stats["Other"] = 0

chosen_path = ttk.Label(textvariable=folderpath, font=("Arial", 10), foreground="Black")
chosen_path.grid(row=1, column=1, sticky='NS')


# Storing path in a variable


def openfolder():
    # Store the chosen folder path in a variable
    path = filedialog.askdirectory()
    if path:
        folderpath.set(path)

# Weighing rows and columns * I don't know what that means but it's a thing
for i in range(3):
    win.grid_rowconfigure(i, weight=1)
    win.grid_columnconfigure(i, weight=1)


#Defining buttons
Choose_Folder = ttk.Button(text="Choose Folder", command=openfolder, bootstyle=(INFO, OUTLINE))
Choose_Folder.grid(row=0, column=1, sticky='S', pady=10, padx=10,)

#Defining Labels

Title = ttk.Label(win, text="File Organizer", font=("Arial", 20, "bold"), bootstyle=PRIMARY)
Title.grid(row=0, column=0, columnspan=3, sticky="NEW", pady=10)

stats_box = Text(win, height=10, width=40, state="disabled")
stats_box.grid(row=1, column=0, sticky="WNS", padx= 20)

###Sorting function###
history = []

def update_stats():
    stat_sum = "\n".join([f"- {category}: {count}" for category, count in stats.items()])
    stats_box.configure(state="normal")
    stats_box.delete("1.0", "end")
    stats_box.insert("end", stat_sum)
    stats_box.configure(state="disabled")

def sorting():
    for key in stats:
        stats[key] = 0


    if not folderpath.get():
        from tkinter import messagebox
        mb = Messagebox.ok(" ⚠️ Please choose a folder", "No folder chosen")
        return


    path = Path(folderpath.get())

    # Iterates through all Files after storing them in a list
    for file in list(path.iterdir()):
        # Skip folders
        if file.is_dir():
            continue

        # iterates through every type of file in the dictionary
        for category, extentions in categories.items():
            # Checks what category the file belongs to, then moves it to its own folder
            if file.suffix.lower() in extentions:
                document_folder = path / category
                document_folder.mkdir(exist_ok=True)
                dest = document_folder / file.name
                shutil.move(str(file), str(dest))
                history.append((dest, file))
                stats[category] += 1
                break
        # Puts extensions that are not in the dictionary in a separate folder
        else:
            junk_folder = path / 'Other'
            junk_folder.mkdir(exist_ok=True)
            dest = junk_folder / file.name
            shutil.move(str(file), str(dest))
            history.append((dest, file))
            stats["Other"] += 1
        done = Label(text="Sorting Done")
        done.grid(row=2, column=1)
    update_stats()

Sort = ttk.Button(text="Sort Files", command=sorting, bootstyle=PRIMARY)
Sort.grid(row=2, column=1, sticky='N', pady=10, padx=10)

def undo():
    while history:
        dest, original = history.pop()
        shutil.move(str(dest), str(original))

Undo = ttk.Button(text="Undo Last Sort", command=undo, bootstyle=DANGER)
Undo.grid(row=2, column=0, sticky="SW", pady=10, padx=10)

footer = Label(win, text="Shortcuts: Ctrl+O -> Open | Ctrl+S -> Sort | Ctrl+Z -> Undo | Ctrl+Q -> Quit", font=("Arial", 8))
footer.grid(row=3, column=0, columnspan=3, sticky="s")

win.bind("<Control-o>", lambda e: openfolder())
win.bind("<Control-s>", lambda e: sorting())
win.bind("<Control-z>", lambda e: undo())
win.bind("<Control-q>", lambda e: win.destroy())


# Mainloop
win.mainloop()