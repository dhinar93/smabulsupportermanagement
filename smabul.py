# ============================================
# SUPPORTER MANAGEMENT SYSTEM - SMABUL BOYS
# CLI Version - Python Standard Library Only
# ============================================

# Fungsi header biar tampilan aplikasi lebih keren setiap buka menu
def header():
    print("\n" + "=" * 60)
    print("        ____  __  __     _     ____   _    _ _        ")
    print("       / ___||  \/  |   / \    | __ )  | |  | | |      ")
    print("       \___ \| |\/| |  / _ \   |  _ \  | |  | | |    ")
    print("        ___) | |  | | / ___ \  | |_) | | |__| | |___   ")
    print("       |____/|_|  |_|/_/   \ \_||____/ \ \___/|_____/")
    print("             SMABUL SUPPORTER MANAGEMENT (SSM)           ")
    print("-" * 60)
    print("      Solidarity • Spirit • Support — We Are SMABUL!      ")
    print("=" * 60 + "\n")


# ============================================
# FITUR PEMBELIAN TIKET
# ============================================

def beli_tiket(data_tiket, loyalitas, keuangan):
    header()
    print("=== PEMBELIAN TIKET SUPPORTER ===")

    # Input nama kelas (contoh: XI-1)
    kelas = input("Masukkan nama kelas (Contoh : XI-1) : ").upper()

    # Input jumlah tiket
    try:
        total_tiket = int(input("Jumlah tiket yang dibeli kelas: "))
        if total_tiket <= 0:
            print("Jumlah tiket harus lebih dari 0!")
            return
    except ValueError:
        print("Input harus berupa angka!")
        return

    # Validasi jumlah motor dan kendaraan umum
    # Motor + Umum TIDAK boleh lebih besar dari total tiket
    while True:
        try:
            motor = int(input("Jumlah siswa naik motor: "))
            umum = int(input("Jumlah siswa naik kendaraan umum: "))

            if motor < 0 or umum < 0:
                print("Jumlah tidak boleh negatif.")
                continue

            # Pengecekan biar tidak lebih
            if motor + umum > total_tiket:
                print("\nERROR: Motor + Umum melebihi total tiket!")
                print(f"Total tiket: {total_tiket}, Motor + Umum: {motor + umum}")
                print("Silakan input ulang.\n")
            else:
                break
        except ValueError:
            print("Input harus angka!")
            continue

    # Menyimpan data pembelian tiket
    data_tiket[kelas] = {"tiket": total_tiket, "motor": motor, "umum": umum}

    # Menambahkan poin loyalitas per kelas
    if kelas not in loyalitas:
        loyalitas[kelas] = 0
    loyalitas[kelas] += total_tiket  # poin = jumlah tiket

    # Harga tiket 10.000
    pemasukkan_tiket = total_tiket * 10000
    keuangan["pemasukkan_tiket"] += pemasukkan_tiket

    # Iuran transport 5000 untuk yang naik kendaraan umum
    iuran = umum * 5000
    keuangan["pengeluaran_transport"] += iuran

    # Output ringkas biar panitia bisa mengecek ulang
    print("\n=== DATA BERHASIL DISIMPAN ===")
    print(f"Kelas: {kelas}")
    print(f"Total Tiket: {total_tiket}")
    print(f"Motor: {motor}, Umum: {umum}")
    print(f"Poin Loyalitas: {loyalitas[kelas]} poin")
    print(f"Pemasukkan Tiket: Rp{pemasukkan_tiket}")
    print(f"Iuran Transport Umum: Rp{iuran}")


# ============================================
# FITUR PEMBELIAN MERCHANDISE
# ============================================

def beli_merchandise(merch_data, keuangan):
    header()

    # Daftar barang pakai angka biar tidak salah ketik
    items = {
        1: ("KAOS", 85000),
        2: ("SYAL", 30000),
        3: ("GANTUNGAN KUNCI", 15000)
    }

    print("=== PEMBELIAN MERCHANDISE ===")
    print("Daftar Barang:")

    # Menampilkan menu barang
    for nomor, (nama, harga) in items.items():
        print(f"{nomor}. {nama} - Rp{harga}")

    nama = input("\nMasukkan nama pembeli (Nama Lengkap): ")
    kelas = input("Masukkan kelas pembeli (Contoh : XI-1): ").upper()

    # Pilih barang lewat angka, bukan ketik manual
    try:
        pilihan_barang = int(input("Pilih barang (1/2/3): "))
        if pilihan_barang not in items:
            print("Pilihan tidak valid!")
            return
    except ValueError:
        print("Input harus berupa angka!")
        return

    barang, harga = items[pilihan_barang]

    # Input jumlah barang
    try:
        jumlah = int(input("Jumlah pembelian: "))
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            return
    except ValueError:
        print("Jumlah harus angka!")
        return

    total = jumlah * harga

    # Simpan data pembelian
    merch_data.append({
        "nama": nama,
        "kelas": kelas,
        "barang": barang,
        "jumlah": jumlah,
        "total": total
    })

    keuangan["pemasukkan_merch"] += total

    print(f"\nTotal Harga: Rp{total}")
    print("Pembelian berhasil dicatat.")


# ============================================
# FITUR CEK LOYALITAS
# ============================================

def cek_loyalitas(loyalitas):
    header()
    print("=== POIN LOYALITAS PER KELAS ===")

    # Menampilkan poin setiap kelas
    for kelas, poin in loyalitas.items():
        print(f"{kelas} : {poin} poin")


# ============================================
# FITUR INPUT PENGELUARAN MANUAL
# ============================================

def tambah_pengeluaran_manual(keuangan):
    header()
    print("=== TAMBAH PENGELUARAN MANUAL ===")

    # Input pengeluaran bebas, misal banner, cat, dll.
    nama = input("Nama pengeluaran: ")

    try:
        nominal = int(input("Nominal (Rp): "))
        if nominal <= 0:
            print("Nominal harus lebih dari 0!")
            return
    except ValueError:
        print("Nominal harus angka!")
        return

    keuangan["pengeluaran_lain"] += nominal
    print("Pengeluaran berhasil dicatat.")


# ============================================
# FITUR REKAP KEUANGAN DI LAYAR
# ============================================

def rekap_keuangan(keuangan):
    header()
    print("=== REKAP KEUANGAN  ===")

    # Menghitung total pemasukkan dan pengeluaran
    total_pemasukkan = keuangan["pemasukkan_tiket"] + keuangan["pemasukkan_merch"]
    total_pengeluaran = keuangan["pengeluaran_transport"] + keuangan["pengeluaran_lain"]

    print(f"Pemasukkan Tiket      : Rp{keuangan['pemasukkan_tiket']}")
    print(f"Pemasukkan Merchandise: Rp{keuangan['pemasukkan_merch']}")
    print(f"TOTAL PEMASUKKAN      : Rp{total_pemasukkan}")

    print(f"\nPengeluaran Transport : Rp {keuangan['pengeluaran_transport']}")
    print(f"Pengeluaran Lain-Lain : Rp {keuangan['pengeluaran_lain']}")
    print(f"TOTAL PENGELUARAN     : Rp{total_pengeluaran}")

    print(f"\nSaldo Akhir           : Rp{total_pemasukkan - total_pengeluaran}")


# ============================================
# FITUR CETAK LAPORAN KE FILE TXT
# ============================================

def cetak_laporan_keuangan(keuangan):
    header()

    total_pemasukkan = keuangan["pemasukkan_tiket"] + keuangan["pemasukkan_merch"]
    total_pengeluaran = keuangan["pengeluaran_transport"] + keuangan["pengeluaran_lain"]
    saldo = total_pemasukkan - total_pengeluaran

    # Isi laporan yang akan disimpan ke file txt
    isi = (
        "=== LAPORAN KEUANGAN SUPPORTER SMABUL BOYS ===\n"
        f"Pemasukkan Tiket: Rp{keuangan['pemasukkan_tiket']}\n"
        f"Pemasukkan Merchandise: Rp{keuangan['pemasukkan_merch']}\n"
        f"Total Pemasukkan: Rp{total_pemasukkan}\n\n"
        f"Pengeluaran Transport Umum: Rp{keuangan['pengeluaran_transport']}\n"
        f"Pengeluaran Lain-Lain: Rp{keuangan['pengeluaran_lain']}\n"
        f"Total Pengeluaran: Rp{total_pengeluaran}\n\n"
        f"Saldo Akhir: Rp{saldo}\n"
    )

    # Menulis file txt
    with open("laporan_keuangan.txt", "w") as file:
        file.write(isi)

    print("Laporan berhasil dicetak sebagai 'laporan_keuangan.txt'.")


# ============================================
# FITUR TENTANG APLIKASI
# ============================================

def tentang_aplikasi():
    header()
    print("=== TENTANG APLIKASI SMABUL SUPPORTER MANAGEMENT ===\n")
    print("Nama Aplikasi : SMABUL Supporter Management (SSM)")
    print("Versi         : 1.0 (CLI Edition)")
    print("Dibuat Untuk  : Manajemen supporter, tiket, merchandise, dan keuangan")
    print("Developer     : Tim SMABUL Boys / Project Siswa")
    print("Tagline       : Solidarity • Spirit • Support — We Are SMABUL!\n")
    print("Deskripsi:")
    print("Aplikasi ini dibuat sebagai alat bantu kegiatan supporter sekolah,")
    print("mulai dari urusan tiket, merchandise, sampai laporan keuangan.")
    print("Tujuan:")
    print("- Meningkatkan keteraturan kegiatan supporter")
    print("- Membuat manajemen dana lebih rapi dan transparan\n")
    print("Terima kasih telah menggunakan aplikasi ini!")


# ============================================
# MAIN MENU
# ============================================

def main():
    # Semua data disimpan dalam variabel dictionary dan list
    data_tiket = {}
    merch_data = []
    loyalitas = {}

    # Data keuangan
    keuangan = {
        "pemasukkan_tiket": 0,
        "pemasukkan_merch": 0,
        "pengeluaran_transport": 0,
        "pengeluaran_lain": 0
    }

    # Loop menu utama
    while True:
        header()
        print("1. Pembelian Tiket")
        print("2. Pembelian Merchandise")
        print("3. Cek Poin Loyalitas")
        print("4. Tambah Pengeluaran Manual")
        print("5. Rekap Keuangan")
        print("6. Cetak Laporan Keuangan (TXT)")
        print("7. Tentang Aplikasi")
        print("0. Keluar")

        pilihan = input("\nPilih menu: ")

        # match-case biar lebih rapi daripada if-elif panjang
        match pilihan:
            case "1":
                beli_tiket(data_tiket, loyalitas, keuangan)
            case "2":
                beli_merchandise(merch_data, keuangan)
            case "3":
                cek_loyalitas(loyalitas)
            case "4":
                tambah_pengeluaran_manual(keuangan)
            case "5":
                rekap_keuangan(keuangan)
            case "6":
                cetak_laporan_keuangan(keuangan)
            case "7":
                tentang_aplikasi()
            case "0":
                print("\nProgram selesai. Terima kasih!")
                break
            case _:
                print("Menu tidak valid!")

main()
