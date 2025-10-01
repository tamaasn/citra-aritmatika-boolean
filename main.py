import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk

root = tk.Tk()
root.title("XOR, OR, AND, NOT")

MAX_SIZE = (200, 200)

frame = tk.Frame(root, bd=2)
frame.pack(padx=10, pady=10, fill="both", expand=True)

control_frame = tk.Frame(root, bd=2)
control_frame.pack(padx=10, pady=10, fill="x")

label1 = tk.Label(frame, text="Citra 1")
label1.pack()

label_img1 = tk.Label(frame, text="Citra 1 akan muncul di sini")
label_img1.pack()

label2 = tk.Label(frame, text="Citra 2")
label2.pack()

label_img2 = tk.Label(frame, text="Citra 2 akan muncul di sini")
label_img2.pack()

label_img = tk.Label(frame, text="Output akan muncul di sini")
label_img.pack()

img1 = None
img2 = None

def or_gate():
    global img1, img2
    if img1 is None or img2 is None:
        messagebox.showwarning("Belum ada gambar", "Silahkan pilih dulu")
        return
    w, h = img1.size
    or_base = Image.new("L", (w, h))
    or_pixels = or_base.load()
    img1_gray = img1.convert("L")
    img2_gray = img2.convert("L")
    img1_pixels = img1_gray.load()
    img2_pixels = img2_gray.load()
    for y in range(h):
        for x in range(w):
            or_pixels[x, y] = img1_pixels[x, y] | img2_pixels[x, y]
    preview = or_base.copy()
    preview.thumbnail(MAX_SIZE)
    or_photo = ImageTk.PhotoImage(preview)
    label_img.config(image=or_photo)
    label_img.img = or_photo

def xor_gate():
    global img1, img2
    if img1 is None or img2 is None:
        messagebox.showwarning("Belum ada gambar", "Silahkan pilih dulu")
        return
    w, h = img1.size
    xor_base = Image.new("L", (w, h))
    xor_pixels = xor_base.load()
    img1_pixels = img1.load()
    img2_pixels = img2.load()
    for y in range(h):
        for x in range(w):
            xor_pixels[x, y] = img1_pixels[x, y] ^ img2_pixels[x, y]
    preview = xor_base.copy()
    preview.thumbnail(MAX_SIZE)
    xor_photo = ImageTk.PhotoImage(preview)
    label_img.config(image=xor_photo)
    label_img.img = xor_photo

def and_gate():
    global img1, img2
    if img1 is None or img2 is None:
        messagebox.showwarning("Belum ada gambar", "Silahkan pilih dulu")
        return
    w, h = img1.size
    and_base = Image.new("L", (w, h))
    and_pixels = and_base.load()
    img1_pixels = img1.load()
    img2_pixels = img2.load()
    for y in range(h):
        for x in range(w):
            and_pixels[x, y] = img1_pixels[x, y] & img2_pixels[x, y]
    preview = and_base.copy()
    preview.thumbnail(MAX_SIZE)
    and_photo = ImageTk.PhotoImage(preview)
    label_img.config(image=and_photo)
    label_img.img = and_photo

def not_gate():
    global img1
    if img1 is None:
        messagebox.showwarning("Belum ada gambar", "Silahkan pilih dulu")
        return
    w, h = img1.size
    not_base = Image.new("L", (w, h))
    not_pixels = not_base.load()
    img1_pixels = img1.load()
    for y in range(h):
        for x in range(w):
            not_pixels[x, y] = 255 - img1_pixels[x, y]
    preview = not_base.copy()
    preview.thumbnail(MAX_SIZE)
    not_photo = ImageTk.PhotoImage(preview)
    label_img.config(image=not_photo)
    label_img.img = not_photo

def open_file(choice):
    global img1, img2, label_img1, label_img2
    file_path = filedialog.askopenfilename(
        title="Pilih gambar",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if not file_path:
        return
    img = Image.open(file_path).convert("L")
    preview = img.copy()
    preview.thumbnail(MAX_SIZE)
    tk_preview = ImageTk.PhotoImage(preview)
    if choice == 1:
        label_img1.config(image=tk_preview)
        label_img1.img = tk_preview
        img1 = img
    else:
        label_img2.config(image=tk_preview)
        label_img2.img = tk_preview
        img2 = img

btn_open1 = tk.Button(control_frame, text="Pilih gambar pertama", command=lambda: open_file(1))
btn_open2 = tk.Button(control_frame, text="Pilih gambar kedua", command=lambda: open_file(2))
btn_or = tk.Button(control_frame, text="OR", command=or_gate)
btn_and = tk.Button(control_frame, text="AND", command=and_gate)
btn_xor = tk.Button(control_frame, text="XOR", command=xor_gate)
btn_not = tk.Button(control_frame, text="NOT", command=not_gate)

btn_open1.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_open2.grid(row=0, column=1, sticky="ew", padx=5, pady=5)
btn_or.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
btn_and.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
btn_xor.grid(row=1, column=2, sticky="ew", padx=5, pady=5)
btn_not.grid(row=1, column=3, sticky="ew", padx=5, pady=5)

for i in range(4):
    control_frame.grid_columnconfigure(i, weight=1)

root.geometry("480x640")
root.mainloop()
