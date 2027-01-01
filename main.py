
import tkinter as tk
from tkinter import messagebox, filedialog

def generate_cv():
    name = name_entry.get()
    father = father_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_entry.get()
    education = education_entry.get()
    skills = skills_entry.get()
    experience = experience_entry.get()

    if not name:
        messagebox.showwarning("Warning", "Please enter your name")
        return

    cv = f"""
================================
          CURRICULUM VITAE
================================

PERSONAL INFORMATION

Name: {name}
Father Name: {father}
Email: {email}
Phone: {phone}
Address: {address}

EDUCATION

{education}

SKILLS

{skills}

WORK EXPERIENCE

{experience}

================================
          THANK YOU
================================
"""

    preview.delete("1.0", tk.END)
    preview.insert(tk.END, cv)


def save_cv():
    content = preview.get("1.0", tk.END)

    if not content.strip():
        messagebox.showwarning("Warning", "Generate your CV first!")
        return

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)

        messagebox.showinfo("Success", "Your CV has been saved!")


root = tk.Tk()
root.title("My CV Maker Software")
root.geometry("750x750")
root.configure(bg="#eaf0f6")

title = tk.Label(
    root,
    text="MY CV MAKER",
    font=("Arial", 22, "bold"),
    bg="#eaf0f6",
    fg="#17365d"
)
title.pack(pady=15)

form = tk.Frame(root, bg="#eaf0f6")
form.pack(padx=20, fill="x")

fields = [
    "Full Name",
    "Father Name",
    "Email Address",
    "Phone Number",
    "Address",
    "Education",
    "Skills",
    "Work Experience"
]

entries = []

for field in fields:
    label = tk.Label(
        form,
        text=field,
        font=("Arial", 10, "bold"),
        bg="#eaf0f6"
    )
    label.pack(anchor="w")

    entry = tk.Entry(form, font=("Arial", 11))
    entry.pack(fill="x", pady=4)

    entries.append(entry)

(
    name_entry,
    father_entry,
    email_entry,
    phone_entry,
    address_entry,
    education_entry,
    skills_entry,
    experience_entry
) = entries

generate_button = tk.Button(
    root,
    text="GENERATE CV",
    command=generate_cv,
    bg="#1769aa",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=20
)
generate_button.pack(pady=12)

preview = tk.Text(root, height=12, font=("Arial", 10))
preview.pack(padx=20, fill="both", expand=True)

save_button = tk.Button(
    root,
    text="SAVE CV",
    command=save_cv,
    bg="#16834a",
    fg="white",
    font=("Arial", 12, "bold")
)
save_button.pack(pady=15)

root.mainloop()
