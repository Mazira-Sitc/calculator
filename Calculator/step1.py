# TAHAP I
# =================================================================
# INISIALISASI & KONFIGURASI JENDELA UTAMA (GUI)
# =================================================================
# 1. Memanggil Pustaka Tkinter
import tkinter as tk

# 2. Membuat Custom Variable Jendela Utama Aplikasi
layar_utama = tk.Tk()

# 3. Mengatur Atribut Jendela Utama Aplikasi (Judul, Ukuran, dan Warna Background)
layar_utama.title("Kalkulator")
layar_utama.geometry("350x500")
layar_utama.configure(bg="#17171c") 




# LOOPING 
# Didahulukan setelah INISIALISASI & KONFIGURASI JENDELA UTAMA (GUI)
# Agar aplikasi GUI berjalan dan merespon interaksi pengguna
layar_utama.mainloop()