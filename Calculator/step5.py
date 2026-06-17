# TAHAP I
# ========================================================================================
# INISIALISASI & KONFIGURASI JENDELA UTAMA (GUI)
# ======= 1. Memanggil Pustaka Tkinter
import tkinter as tk

# ======= 2. Membuat Custom Variable Jendela Utama Aplikasi
layar_utama = tk.Tk()

# ======= 3. Mengatur Atribut Jendela Utama Aplikasi (Judul, Ukuran, dan Warna Background)
layar_utama.title("Kalkulator")
layar_utama.geometry("350x500")
layar_utama.configure(bg="#17171c") 
# ========================================================================================


# TAHAP 2
# ========================================================================================
# DEKLARASI VARIABEL PEMPROSES DATA
# Membuat Variable Papan Hitung sebagai memori penyimpan input string angka/operator
papan_hitung = "" 
# ========================================================================================

# TAHAP 3
# ========================================================================================
# PEMBUATAN FUNGSI LOGIKA (DUMMY / SEMENTARA)
# Fungsi dikosongkan dengan 'pass' agar tombol yang akan dibuat bisa merujuk ke fungsi ini 
# ======= 1. Fungsi dummy untuk tombol angka & operator
def tekan_tombol(num):
  pass

# ======= 2. Fungsi dummy untuk tombol sama dengan (=)
def hitung():
  pass

# ======= 3. Fungsi dummy untuk tombol reset (C)
def hapus_semua():
  pass
# ========================================================================================

# TAHAP 4
# ========================================================================================
# PEMBUATAN LAYAR TAMPILAN PAPAN ANGKA DAN OPERATOR
# ======= 1. Membuat variabel Tkinter untuk sinkronisasi teks pada komponen Entry
string_tampilan = tk.StringVar()

# ======= 2. Membuat komponen widget Entry untuk layar kalkulator
layar = tk.Entry(
  layar_utama, 
  textvariable=string_tampilan, 
  font=("Helvetica", 36), 
  bd=0, 
  bg="#fafefa", 
  fg="white", 
  justify="right"
)
layar.pack(fill="both", ipadx=10, ipady=30, padx=10, pady=10)
# ========================================================================================

# TAHAP 5
# ========================================================================================
# PEMBUATAN DAN KONFIGURASI WIDGET FRAME TOMBOL
# ======= 1. Membuat Frame khusus sebagai tempat meletakkan susunan tombol
frame_tombol = tk.Frame(layar_utama, bg="#f6fbf7") 
frame_tombol.pack(fill="both", expand=True, padx=10, pady=10)

# ======= 2. Konfigurasi grid layout agar ukuran tombol bisa membesar/mengecil secara proporsional
for i in range(5):
  frame_tombol.rowconfigure(i, weight=1)
for i in range(4):
  frame_tombol.columnconfigure(i, weight=1)
# ========================================================================================




# LOOPING 
# Didahulukan setelah INISIALISASI & KONFIGURASI JENDELA UTAMA (GUI)
# Agar aplikasi GUI berjalan dan merespon interaksi pengguna
layar_utama.mainloop()