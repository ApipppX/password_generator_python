import tkinter as tk
from tkinter import messagebox, ttk
import random
import string

COLORS = {
    'bg': '#F4F7F6',        
    'card': '#FFFFFF',      
    'indigo': '#4C51BF',    
    'silver': '#E2E8F0',    
    'text_dark': '#2D3748', 
    'text_light': '#718096',
    'accent': '#63B3ED',     
}

FONTS = {
    'header': ('Segoe UI', 16, 'bold'),
    'label': ('Segoe UI', 10),
    'control': ('Segoe UI', 12, 'bold'),
    'mono': ('Consolas', 18, 'bold'), 
}

def generate_password():
    try:
        length = length_var.get()
        if length <= 0:
            messagebox.showerror("Error", "Panjang kata sandi harus lebih dari 0!")
            return
        
        char_set = ""
        if lower_var.get(): char_set += string.ascii_lowercase
        if upper_var.get(): char_set += string.ascii_uppercase
        if num_var.get(): char_set += string.digits
        if sym_var.get(): char_set += string.punctuation

        if not char_set:
            messagebox.showwarning("Peringatan", "Pilih setidaknya satu jenis karakter!")
            result_display.delete(0, tk.END) 
        
        password = ''.join(random.choice(char_set) for _ in range(length))
        
        result_display.config(state='normal')
        result_display.delete(0, tk.END)
        result_display.insert(0, password)
        result_display.config(state='readonly')

        update_strength_meter(length, char_set)

    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")

def copy_to_clipboard():
    password = result_display.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        
        copy_btn.config(text="✅ Berhasil Disalin!", bg=COLORS['accent'])
        root.after(2000, lambda: copy_btn.config(text="Salin Kata Sandi", bg=COLORS['indigo']))
    else:
        messagebox.showwarning("Peringatan", "Belum ada kata sandi yang dibuat!")

def update_strength_meter(length, char_set):
    """Menampilkan visualisasi kekuatan kata sandi (sederhana)."""
    variety_score = 0
    if lower_var.get(): variety_score += 1
    if upper_var.get(): variety_score += 1
    if num_var.get(): variety_score += 1
    if sym_var.get(): variety_score += 1

    score = length * variety_score
    
    if score < 20:   color, label = "#E53E3E", "Lemah"
    elif score < 40: color, label = "#DD6B20", "Sedang"
    else:            color, label = "#38A169", "Kuat"

    strength_bar.delete("all")
    strength_bar.create_rectangle(0, 0, 300, 10, fill="#E2E8F0", outline="") # Background
    strength_bar.create_rectangle(0, 0, min(300, score*3), 10, fill=color, outline="") # Bar
    strength_label.config(text=f"Kekuatan: {label}", fg=color)

# --- Inisialisasi Aplikasi Utama ---
root = tk.Tk()
root.title("Secure Password Hub")
root.geometry("450x620")
root.configure(bg=COLORS['bg'])
root.resizable(False, False) 

style = ttk.Style()
style.theme_use('clam')
style.configure("TCheckbutton", background=COLORS['card'], foreground=COLORS['text_dark'], font=FONTS['label'])
style.configure("TScale", background=COLORS['card'], troughcolor=COLORS['silver'], sliderlength=20, sliderthickness=15)
style.configure("TSpinbox", background=COLORS['card'], foreground=COLORS['text_dark'], font=FONTS['control'], fieldbackground=COLORS['card'], arrowcolor=COLORS['indigo'])

# --- HEADER SECTION ---
header_frame = tk.Frame(root, bg=COLORS['indigo'], pady=20)
header_frame.pack(fill=tk.X)
tk.Label(header_frame, text="SECURE PASSWORD HUB", font=FONTS['header'], fg="white", bg=COLORS['indigo']).pack()

# --- MAIN CARD SECTION ---
main_frame = tk.Frame(root, bg=COLORS['card'], pady=30, padx=30, highlightthickness=1, highlightbackground=COLORS['silver'])
main_frame.place(relx=0.5, rely=0.55, anchor=tk.CENTER, width=400, height=520)

# Konfigurasi Kata Sandi
tk.Label(main_frame, text="KONFIGURASI KATA SANDI", font=FONTS['label'], fg=COLORS['text_light'], bg=COLORS['card']).pack(anchor=tk.W)

# Panjang (Slider & Spinbox sinkron)
length_var = tk.IntVar(value=12)
len_frame = tk.Frame(main_frame, bg=COLORS['card'], pady=10)
len_frame.pack(fill=tk.X)
tk.Label(len_frame, text="Panjang:", font=FONTS['label'], fg=COLORS['text_dark'], bg=COLORS['card']).pack(side=tk.LEFT, padx=(0, 10))
length_scale = ttk.Scale(len_frame, from_=6, to=32, orient=tk.HORIZONTAL, variable=length_var, style="TScale")
length_scale.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
length_spin = ttk.Spinbox(len_frame, from_=6, to=32, width=3, textvariable=length_var, style="TSpinbox")
length_spin.pack(side=tk.LEFT, padx=(10, 0))

# Jenis Karakter
lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
num_var = tk.BooleanVar(value=True)
sym_var = tk.BooleanVar(value=False)

options_frame = tk.Frame(main_frame, bg=COLORS['card'], pady=10)
options_frame.pack(fill=tk.X)
ttk.Checkbutton(options_frame, text="Lowercase (a)", variable=lower_var).pack(anchor=tk.W, pady=2)
ttk.Checkbutton(options_frame, text="Uppercase (A)", variable=upper_var).pack(anchor=tk.W, pady=2)
ttk.Checkbutton(options_frame, text="Numbers (1)", variable=num_var).pack(anchor=tk.W, pady=2)
ttk.Checkbutton(options_frame, text="Symbols (!@#)", variable=sym_var).pack(anchor=tk.W, pady=2)

# Divider visual
tk.Frame(main_frame, height=1, bg=COLORS['silver']).pack(fill=tk.X, pady=20)

# 2. HASIL GENERASI
tk.Label(main_frame, text="KATA SANDI YANG DIHASILKAN", font=FONTS['label'], fg=COLORS['text_light'], bg=COLORS['card']).pack(anchor=tk.W)

result_display = tk.Entry(main_frame, font=FONTS['mono'], fg=COLORS['accent'], bg=COLORS['bg'], relief=tk.FLAT, justify=tk.CENTER)
result_display.insert(0, "")
result_display.config(state='readonly')
result_display.pack(fill=tk.X, pady=10, ipady=10)

strength_label = tk.Label(main_frame, text="Kekuatan: Menunggu", font=FONTS['label'], fg=COLORS['text_light'], bg=COLORS['card'])
strength_label.pack(anchor=tk.W, pady=(5, 0))
strength_bar = tk.Canvas(main_frame, height=10, bg=COLORS['card'], highlightthickness=0)
strength_bar.create_rectangle(0, 0, 300, 10, fill=COLORS['silver'], outline="") # Initial grey bar
strength_bar.pack(fill=tk.X, pady=(0, 20))

gen_btn = tk.Button(main_frame, text="GENERATE KATA SANDI", command=generate_password, 
                    bg=COLORS['indigo'], fg="white", font=FONTS['control'], 
                    relief=tk.FLAT, pady=10, activebackground="#5A67D8", activeforeground="white")
gen_btn.pack(fill=tk.X, pady=10)

copy_btn = tk.Button(main_frame, text="Salin Kata Sandi", command=copy_to_clipboard, 
                     bg="#424141", fg="white", font=FONTS['label'], 
                     relief=tk.FLAT, activebackground="#E2E8F0", activeforeground="#2D3748")
copy_btn.pack(pady=5, ipadx=10)

gen_btn.bind("<Enter>", lambda e: gen_btn.config(bg="#5A67D8"))
gen_btn.bind("<Leave>", lambda e: gen_btn.config(bg=COLORS['indigo']))
copy_btn.bind("<Enter>", lambda e: copy_btn.config(bg="#E2E8F0", fg="#2D3748"))
copy_btn.bind("<Leave>", lambda e: copy_btn.config(bg="#424141", fg="white"))

root.mainloop()