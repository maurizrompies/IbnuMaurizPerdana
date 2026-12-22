import tkinter as tk
from tkinter import messagebox

# ==========================================
# APLIKASI INTERAKTIF SISTEM TABEL PERIODIK
# Dibuat dengan Python Tkinter untuk VS Code
# ==========================================

# Data unsur dasar untuk contoh aplikasi
elements = [
    {"no": 1, "symbol": "H", "name": "Hidrogen", "group": 1, "period": 1, "config": "1", "category": "Nonlogam"},
    {"no": 2, "symbol": "He", "name": "Helium", "group": 18, "period": 1, "config": "2", "category": "Gas mulia"},
    {"no": 3, "symbol": "Li", "name": "Litium", "group": 1, "period": 2, "config": "2, 1", "category": "Logam alkali"},
    {"no": 4, "symbol": "Be", "name": "Berilium", "group": 2, "period": 2, "config": "2, 2", "category": "Logam alkali tanah"},
    {"no": 5, "symbol": "B", "name": "Boron", "group": 13, "period": 2, "config": "2, 3", "category": "Metaloid"},
    {"no": 6, "symbol": "C", "name": "Karbon", "group": 14, "period": 2, "config": "2, 4", "category": "Nonlogam"},
    {"no": 7, "symbol": "N", "name": "Nitrogen", "group": 15, "period": 2, "config": "2, 5", "category": "Nonlogam"},
    {"no": 8, "symbol": "O", "name": "Oksigen", "group": 16, "period": 2, "config": "2, 6", "category": "Nonlogam"},
    {"no": 9, "symbol": "F", "name": "Fluorin", "group": 17, "period": 2, "config": "2, 7", "category": "Halogen"},
    {"no": 10, "symbol": "Ne", "name": "Neon", "group": 18, "period": 2, "config": "2, 8", "category": "Gas mulia"},
    {"no": 11, "symbol": "Na", "name": "Natrium", "group": 1, "period": 3, "config": "2, 8, 1", "category": "Logam alkali"},
    {"no": 12, "symbol": "Mg", "name": "Magnesium", "group": 2, "period": 3, "config": "2, 8, 2", "category": "Logam alkali tanah"},
    {"no": 13, "symbol": "Al", "name": "Aluminium", "group": 13, "period": 3, "config": "2, 8, 3", "category": "Logam"},
    {"no": 14, "symbol": "Si", "name": "Silikon", "group": 14, "period": 3, "config": "2, 8, 4", "category": "Metaloid"},
    {"no": 15, "symbol": "P", "name": "Fosfor", "group": 15, "period": 3, "config": "2, 8, 5", "category": "Nonlogam"},
    {"no": 16, "symbol": "S", "name": "Sulfur", "group": 16, "period": 3, "config": "2, 8, 6", "category": "Nonlogam"},
    {"no": 17, "symbol": "Cl", "name": "Klorin", "group": 17, "period": 3, "config": "2, 8, 7", "category": "Halogen"},
    {"no": 18, "symbol": "Ar", "name": "Argon", "group": 18, "period": 3, "config": "2, 8, 8", "category": "Gas mulia"},
    {"no": 19, "symbol": "K", "name": "Kalium", "group": 1, "period": 4, "config": "2, 8, 8, 1", "category": "Logam alkali"},
    {"no": 20, "symbol": "Ca", "name": "Kalsium", "group": 2, "period": 4, "config": "2, 8, 8, 2", "category": "Logam alkali tanah"},
]

# Warna berdasarkan kategori unsur
category_colors = {
    "Logam alkali": "#F4B183",
    "Logam alkali tanah": "#FFD966",
    "Metaloid": "#A9D18E",
    "Nonlogam": "#9DC3E6",
    "Halogen": "#C5A5E8",
    "Gas mulia": "#76D7C4",
    "Logam": "#B4C7E7",
}

root = tk.Tk()
root.title("Sistem Tabel Periodik - Presentasi Interaktif")
root.geometry("1000x700")
root.configure(bg="#F0F5F9")

# Header
header = tk.Frame(root, bg="#12304A", height=75)
header.pack(fill="x")
tk.Label(
    header, text="SISTEM TABEL PERIODIK",
    font=("Arial", 22, "bold"), fg="white", bg="#12304A"
).pack(pady=18)

main = tk.Frame(root, bg="#F0F5F9")
main.pack(fill="both", expand=True, padx=15, pady=12)

left = tk.Frame(main, bg="#F0F5F9")
left.pack(side="left", fill="both", expand=True)

right = tk.Frame(main, bg="white", width=280, relief="ridge", bd=2)
right.pack(side="right", fill="y", padx=(15, 0))
right.pack_propagate(False)

tk.Label(left, text="Klik simbol unsur untuk melihat informasinya",
         font=("Arial", 12, "bold"), bg="#F0F5F9").pack(pady=5)

periodic_frame = tk.Frame(left, bg="#F0F5F9")
periodic_frame.pack(pady=10)

# Posisi unsur menggunakan periode dan golongan
for element in elements:
    row = element["period"] - 1
    col = element["group"] - 1
    color = category_colors.get(element["category"], "#D9E2F3")

    btn = tk.Button(
        periodic_frame,
        text=f'{element["no"]}\n{element["symbol"]}',
        width=5, height=2,
        font=("Arial", 10, "bold"),
        bg=color, activebackground="#DDEBF7",
        relief="raised", bd=1,
        command=lambda e=element: show_element(e)
    )
    btn.grid(row=row, column=col, padx=2, pady=2)

# Panel informasi
tk.Label(right, text="INFORMASI UNSUR", font=("Arial", 15, "bold"),
         bg="white", fg="#12304A").pack(pady=15)

info_label = tk.Label(
    right, text="Pilih salah satu unsur\npada tabel di sebelah kiri.",
    font=("Arial", 11), bg="white", justify="left",
    wraplength=240, anchor="nw"
)
info_label.pack(padx=15, pady=10, fill="x")

def show_element(element):
    info = (
        f"Nama: {element['name']}\\n\\n"
        f"Simbol: {element['symbol']}\\n\\n"
        f"Nomor atom: {element['no']}\\n\\n"
        f"Golongan: {element['group']}\\n\\n"
        f"Periode: {element['period']}\\n\\n"
        f"Konfigurasi elektron: {element['config']}\\n\\n"
        f"Kategori: {element['category']}"
    )
    info_label.config(text=info)

# Tombol materi
def show_theory():
    messagebox.showinfo(
        "Teori Tabel Periodik",
        "Tabel periodik modern mengurutkan unsur berdasarkan kenaikan nomor atom.\\n\\n"
        "Golongan adalah kolom vertikal. Unsur dalam golongan yang sama umumnya "
        "memiliki sifat kimia mirip.\\n\\n"
        "Periode adalah baris horizontal. Nomor periode berkaitan dengan jumlah "
        "kulit elektron yang terisi pada unsur."
    )

def show_trends():
    messagebox.showinfo(
        "Sifat Keperiodikan",
        "JARI-JARI ATOM\\nCenderung mengecil dari kiri ke kanan dan membesar dari atas ke bawah.\\n\\n"
        "ENERGI IONISASI\\nCenderung meningkat dari kiri ke kanan dan menurun dari atas ke bawah.\\n\\n"
        "ELEKTRONEGATIVITAS\\nCenderung meningkat dari kiri ke kanan dan menurun dari atas ke bawah.\\n\\n"
        "SIFAT LOGAM\\nCenderung berkurang dari kiri ke kanan dan meningkat dari atas ke bawah."
    )

def start_quiz():
    questions = [
        ("Tabel periodik modern disusun berdasarkan:", ["Massa atom", "Nomor atom", "Warna unsur"], 1),
        ("Baris horizontal pada tabel periodik disebut:", ["Golongan", "Periode", "Blok"], 1),
        ("Golongan 18 dikenal sebagai:", ["Halogen", "Gas mulia", "Logam alkali"], 1),
        ("Simbol unsur Natrium adalah:", ["Na", "N", "Ni"], 0),
        ("Jari-jari atom umumnya dari kiri ke kanan dalam satu periode:", ["Membesar", "Mengecil", "Tetap"], 1),
    ]

    score = 0
    for i, (question, options, correct) in enumerate(questions, start=1):
        answer = messagebox.askyesnocancel(
            f"Kuis {i}/{len(questions)}",
            question + "\\n\\n"
            + "\\n".join(f"{j+1}. {option}" for j, option in enumerate(options))
            + "\\n\\nTekan YES untuk pilihan 1, NO untuk pilihan 2.\\n"
            "Untuk pilihan 3 atau membatalkan, tekan CANCEL."
        )
        if answer is True:
            selected = 0
        elif answer is False:
            selected = 1
        else:
            selected = 2
        if selected == correct:
            score += 1

    messagebox.showinfo("Hasil Kuis", f"Nilai kamu: {score} dari {len(questions)}")

# Tombol menu bawah
button_frame = tk.Frame(left, bg="#F0F5F9")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Materi Teori", font=("Arial", 11, "bold"),
          bg="#267A91", fg="white", command=show_theory).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Sifat Keperiodikan", font=("Arial", 11, "bold"),
          bg="#267A91", fg="white", command=show_trends).grid(row=0, column=1, padx=5)

tk.Button(button_frame, text="Mulai Kuis", font=("Arial", 11, "bold"),
          bg="#D7A84A", fg="white", command=start_quiz).grid(row=0, column=2, padx=5)

tk.Label(root, text="Aplikasi pembelajaran Kimia | Python Tkinter",
         font=("Arial", 9), bg="#F0F5F9", fg="#67808D").pack(pady=5)

root.mainloop()
