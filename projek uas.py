# ==========================================
# SISTEM PEMESANAN TIKET BIOSKOP
# ==========================================

from datetime import datetime


HARI_WEEKEND = ("sabtu", "minggu")

users = {
    "admin": {"password": "123", "role": "admin"}
}

films = {
    "F1": {"judul": "SEPORSI MIE AYAM SEBELUM MATI", "durasi": 120, "harga": 40000, "promo_buy1get1" : False},
    "F2": {"judul": "LAUT BERCERITA", "durasi": 150, "harga": 45000, "promo_buy1get1" : False}
}

studios = {
    "S1": {"nama": "Studio 1", "baris": 5, "kolom": 6},
    "S2": {"nama": "Studio 2", "baris": 5, "kolom": 6}
}

jadwals = {
    "J1": {
        "film": "F1", "studio": "S1", "hari": "senin",
        "mulai": 14, "selesai": 16
    },
    "J2": {
        "film": "F2", "studio": "S1", "hari": "sabtu",
        "mulai": 19, "selesai": 22
    },
    "J3": {
        "film": "F1", "studio": "S2", "hari": "senin",
        "mulai": 14, "selesai": 16
        },
    "J4": {
        "film": "F2", "studio": "S2", "hari": "sabtu",
        "mulai": 19, "selesai": 22
    }
}

kursi_terisi = {
    "J1": set(),
    "J2": set(),
    "J3": set(),
    "J4": set()
}

transaksi = []


jajanan = {
    "M1": {"nama": "Popcorn", "harga": 15000},
    "M2": {"nama": "Kentang Goreng", "harga": 12000},
    "M3": {"nama": "Air Mineral", "harga": 8000},
    "M4": {"nama": "Teh", "harga": 10000}
}


kursi = []
for baris in "ABCDE":
    for nomor in range(1, 7):
        kursi.append(baris + str(nomor))



def input_angka(pesan):
    try:
        angka = int(input(pesan))
        if angka < 0:
            print("Angka tidak boleh negatif!")
            return None
        return angka
    except ValueError:
        print("Input harus berupa angka!")
        return None




def lihat_film():
    print("=== DAFTAR FILM ===")
    if not films:
        print("Belum ada data film.")
        return

    for kode, data in films.items():
        status_promo = "BUY 1 GET 1" if data.get("promo_buy1get1", False) else "Tidak ada promo"
        print(f"{kode} | {data['judul']} | "
              f"{data['durasi']} menit | Rp{data['harga']} | {status_promo}")


def tambah_film():
    kode = input("Kode film: ").upper()

    if kode in films:
        print("Kode film sudah digunakan!")
        return

    judul = input("Nama film: ").strip()
    durasi = input_angka("Durasi (menit): ")
    harga = input_angka("Harga tiket: ")

    if judul == "" or durasi is None or harga is None:
        print("Data film tidak valid!")
        return

    if durasi == 0 or harga == 0:
        print("Durasi dan harga harus lebih dari 0!")
        return

    films[kode] = {
        "judul": judul,
        "durasi": durasi,
        "harga": harga,
        "promo_buy1get1": False
    }
    print("Film berhasil ditambahkan!")


def ubah_film():
    lihat_film()
    kode = input("Kode film yang ingin diubah: ").upper()

    if kode not in films:
        print("Film tidak ditemukan!")
        return

    print("Kosongkan jika data tidak ingin diubah.")

    judul = input("Nama film baru: ").strip()
    durasi = input("Durasi baru (menit): ").strip()
    harga = input("Harga baru: ").strip()

    if judul != "":
        films[kode]["judul"] = judul

    try:
        if durasi != "":
            durasi = int(durasi)
            if durasi <= 0:
                print("Durasi harus lebih dari 0!")
                return
            films[kode]["durasi"] = durasi

        if harga != "":
            harga = int(harga)
            if harga <= 0:
                print("Harga harus lebih dari 0!")
                return
            films[kode]["harga"] = harga

    except ValueError:
        print("Durasi dan harga harus berupa angka!")
        return

   
    for data in jadwals.values():
        if data["film"] == kode:
            data["selesai"] = data["mulai"] + (films[kode]["durasi"] + 59) // 60

    print("Data film berhasil diperbarui!")


def hapus_film():
    lihat_film()
    kode = input("Kode film yang ingin dihapus: ").upper()

    # Film tidak boleh dihapus jika masih dipakai oleh jadwal.
    for data in jadwals.values():
        if data["film"] == kode:
            print("Film masih digunakan dalam jadwal!")
            return

    if kode in films:
        del films[kode]
        print("Film berhasil dihapus!")
    else:
        print("Film tidak ditemukan!")


def kelola_promo_film():
    lihat_film()

    if not films:
        return

    kode = input("Masukkan kode film yang ingin diatur promonya: ").upper()

    if kode not in films:
        print("Film tidak ditemukan!")
        return

    print("Status promo saat ini:",
          "Aktif" if films[kode].get("promo_buy1get1", False) else "Tidak aktif")
    print("1. Aktifkan Buy 1 Get 1")
    print("2. Nonaktifkan promo")

    pilih = input("Pilih: ")

    if pilih == "1":
        films[kode]["promo_buy1get1"] = True
        print("Promo Buy 1 Get 1 berhasil diaktifkan untuk film",
              films[kode]["judul"])
    elif pilih == "2":
        films[kode]["promo_buy1get1"] = False
        print("Promo berhasil dinonaktifkan untuk film",
              films[kode]["judul"])
    else:
        print("Pilihan tidak tersedia!")


def kelola_film():
    while True:
        print("=== KELOLA FILM ===")
        print("1. Lihat film")
        print("2. Tambah film")
        print("3. Ubah film (nama, durasi, harga)")
        print("4. Hapus film")
        print("0. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_film()
        elif pilih == "2":
            tambah_film()
        elif pilih == "3":
            ubah_film()
        elif pilih == "4":
            hapus_film()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak tersedia!")




def cek_bentrok(studio, hari, mulai, selesai):
    for data in jadwals.values():
        if data["studio"] == studio and data["hari"] == hari:
            if mulai < data["selesai"] and selesai > data["mulai"]:
                return True
    return False


def tambah_jadwal():
    lihat_film()
    kode = input("Kode jadwal baru: ").upper()

    if kode in jadwals:
        print("Kode jadwal sudah digunakan!")
        return

    id_film = input("Kode film: ").upper()
    id_studio = input("Kode studio (S01/S02): ").upper()

    if id_film not in films or id_studio not in studios:
        print("Kode film atau studio tidak ditemukan!")
        return

    hari = input("Hari (senin-minggu): ").lower()
    daftar_hari = ("senin", "selasa", "rabu", "kamis",
                   "jumat", "sabtu", "minggu")

    if hari not in daftar_hari:
        print("Nama hari tidak valid!")
        return

    mulai = input_angka("Jam mulai (0-23): ")
    if mulai is None or mulai > 23:
        print("Jam mulai tidak valid!")
        return

    durasi = films[id_film]["durasi"]
    lama_tayang = (durasi + 59) // 60
    selesai = mulai + lama_tayang

    if selesai > 24:
        print("Jadwal melewati tengah malam. Silakan pilih jam lain.")
        return

    if cek_bentrok(id_studio, hari, mulai, selesai):
        print("Jadwal bentrok dengan jadwal lain di studio tersebut!")
        return

    jadwals[kode] = {
        "film": id_film,
        "studio": id_studio,
        "hari": hari,
        "mulai": mulai,
        "selesai": selesai
    }
    kursi_terisi[kode] = set()
    print("Jadwal berhasil ditambahkan!")


def lihat_jadwal():
    print("=== DAFTAR JADWAL DAN KURSI ===")

    if not jadwals:
        print("Belum ada jadwal.")
        return

    for kode, data in jadwals.items():
        terisi = len(kursi_terisi[kode])
        tersedia = len(kursi) - terisi

        print("-----------------------------------")
        print("Kode jadwal :", kode)
        print("Film        :", films[data["film"]]["judul"])
        print("Studio      :", studios[data["studio"]]["nama"])
        print("Hari        :", data["hari"].capitalize())
        print("Jam         :", f'{data["mulai"]:02d}:00 - {data["selesai"]:02d}:00')
        print("Kursi terisi:", terisi)
        print("Kursi tersedia:", tersedia)


def hapus_jadwal():
    lihat_jadwal()

    if not jadwals:
        return

    kode = input("Masukkan kode jadwal yang ingin dihapus: ").upper()

    if kode not in jadwals:
        print("Jadwal tidak ditemukan!")
        return

    
    sudah_terjual = any(
        data.get("jenis") == "tiket" and data.get("jadwal") == kode
        for data in transaksi
    )

    if sudah_terjual:
        print("Jadwal tidak dapat dihapus karena tiket sudah terjual!")
        return

    konfirmasi = input(
        f"Yakin ingin menghapus jadwal {kode}? (y/t): "
    ).lower()

    if konfirmasi == "y":
        del jadwals[kode]
        kursi_terisi.pop(kode, None)
        print("Jadwal berhasil dihapus!")
    else:
        print("Penghapusan jadwal dibatalkan!")




def registrasi():
    print("=== REGISTRASI CUSTOMER ===")
    username = input("Buat username: ").strip()

    if username == "" or username in users:
        print("Username kosong atau sudah digunakan!")
        return

    password = input("Buat password: ")
    if password == "":
        print("Password tidak boleh kosong!")
        return

    users[username] = {
        "password": password,
        "role": "customer"
    }
    print("Registrasi berhasil. Silakan login!")


def login():
    print("=== LOGIN ===")
    username = input("Username: ").strip().lower()
    password = input("Password: ")

    if username in users and users[username]["password"] == password:
        print("Login berhasil!")
        return username

    print("Username atau password salah!")
    return None




def denah_kursi(kode_jadwal):
    terisi = kursi_terisi[kode_jadwal]

    print("=== DENAH KURSI ===")
    print("[XX] = Terisi")

    for nomor, nama_kursi in enumerate(kursi, start=1):
        if nama_kursi in terisi:
            print("[XX]", end=" ")
        else:
            print(f"[{nama_kursi}]", end=" ")

        if nomor % 6 == 0:
            print()




def lihat_jajanan():
    print("=== DAFTAR JAJANAN ===")
    for kode, data in jajanan.items():
        print(f"{kode} | {data['nama']} | Rp{data['harga']}")

def pilih_jajanan():
    pesanan = []
    total_jajanan = 0
    lihat_jajanan()
    print("Masukkan 0 jika tidak ingin membeli jajanan.")

    while True:
        kode = input("Kode jajanan: ").upper()
        if kode == "0":
            break
        if kode not in jajanan:
            print("Kode jajanan tidak ditemukan!")
            continue

        jumlah = input_angka("Jumlah: ")
        if jumlah is None or jumlah == 0:
            print("Jumlah harus lebih dari 0!")
            continue

        item = jajanan[kode]
        subtotal = item["harga"] * jumlah
        pesanan.append({"nama": item["nama"], "jumlah": jumlah, "subtotal": subtotal})
        total_jajanan += subtotal
        print(item["nama"], "ditambahkan.")

    return pesanan, total_jajanan




def pesan_tiket(username):
    lihat_jadwal()
    kode = input("Pilih kode jadwal: ").upper()

    if kode not in jadwals:
        print("Jadwal tidak ditemukan!")
        return

    data = jadwals[kode]
    kode_film = data["film"]
    film = films[kode_film]

    # Tentukan promo berdasarkan film pada jadwal yang dipilih.
    promo_aktif = film.get("promo_buy1get1", False)

    harga = film["harga"]
    if data["hari"].lower() in HARI_WEEKEND:
        harga += 10000

    denah_kursi(kode)
    kursi_terisi.setdefault(kode, set())
    tersedia = len(kursi) - len(kursi_terisi[kode])

    if promo_aktif:
        print("PROMO BUY 1 GET 1 AKTIF UNTUK FILM INI!")
        print("Setiap 1 tiket yang dibayar mendapatkan 1 tiket gratis.")
    else:
        print("Film ini tidak mendapatkan promo Buy 1 Get 1.")

    jumlah = input_angka("Jumlah tiket yang dibayar: ")
    if jumlah is None or jumlah == 0:
        print("Jumlah tiket tidak valid!")
        return

    # Jika promo aktif, setiap tiket berbayar membutuhkan satu kursi gratis.
    jumlah_gratis = jumlah if promo_aktif else 0
    jumlah_kursi = jumlah + jumlah_gratis
    jumlah_bayar = jumlah

    if jumlah_kursi > tersedia:
        print("Jumlah kursi tidak mencukupi!")
        print("Kursi yang dibutuhkan:", jumlah_kursi)
        print("Kursi yang tersedia:", tersedia)
        return

    pilihan = set()
    while len(pilihan) < jumlah_kursi:
        nomor = input(f"Pilih kursi ke-{len(pilihan) + 1} dari {jumlah_kursi}: ").upper()

        if nomor not in kursi:
            print("Nomor kursi tidak tersedia!")
        elif nomor in kursi_terisi[kode]:
            print("Kursi sudah dipesan!")
        elif nomor in pilihan:
            print("Kursi tersebut sudah kamu pilih!")
        else:
            pilihan.add(nomor)

    total_tiket = harga * jumlah_bayar
    pesanan_jajanan, total_jajanan = pilih_jajanan()
    total = total_tiket + total_jajanan

    print("=== RINCIAN PEMBAYARAN ===")
    print("Jumlah tiket dibayar:", jumlah_bayar)
    print("Jumlah tiket gratis:", jumlah_gratis)
    print("Jumlah kursi       :", jumlah_kursi)
    print("Total tiket        : Rp", total_tiket)
    print("Total jajanan      : Rp", total_jajanan)
    print("Total pembayaran   : Rp", total)

    bayar = input_angka("Masukkan uang pembayaran: ")
    if bayar is None or bayar < total:
        print("Pembayaran tidak cukup. Pemesanan dibatalkan!")
        return

   
    kursi_terisi[kode].update(pilihan)

   
    daftar_kursi = sorted(pilihan)
    for nomor, nama_kursi in enumerate(daftar_kursi, start=1):
        tiket_gratis = promo_aktif and (nomor % 2 == 0)
        harga_kursi = 0 if tiket_gratis else harga
        kode_booking = f"TIX-{len(transaksi) + 1:03d}"
        waktu_cetak = datetime.now()

        transaksi.append({
            "jenis": "tiket",
            "kode": kode_booking,
            "username": username,
            "jadwal": kode,
            "kursi": nama_kursi,
            "total_bayar": harga_kursi
        })

        print("================================")
        print("          E-TICKET BIOSKOP")
        print("================================")
        print("Kode Booking :", kode_booking)
        print("Pelanggan    :", username)
        print("Film         :", film["judul"])
        print("Studio       :", studios[data["studio"]]["nama"])
        print("Hari         :", data["hari"].capitalize())
        print("Jam Tayang   :", f'{data["mulai"]:02d}:00')
        print("Nomor Kursi  :", nama_kursi)
        if tiket_gratis:
            print("Promo        : BUY 1 GET 1 (GRATIS)")
            print("Harga Tiket  : Rp0")
        else:
            print("Harga Tiket  : Rp", harga)

        if nomor == 1:
            print("Jajanan:")
            if pesanan_jajanan:
                for item in pesanan_jajanan:
                    print(f" - {item['nama']} x{item['jumlah']} = Rp{item['subtotal']}")
            else:
                print(" - Tidak ada")
            print("Total jajanan:", "Rp", total_jajanan)
            print("Total pembayaran seluruh pesanan:", "Rp", total)
            print("Uang pembayaran:", "Rp", bayar)
            print("Kembalian:", "Rp", bayar - total)

        print("Tanggal Cetak:", waktu_cetak.strftime("%d-%m-%Y"))
        print("Waktu Cetak  :", waktu_cetak.strftime("%H:%M:%S"))
        print("================================")
        print(f"               TIKET {nomor}")
        print("================================")

    if total_jajanan > 0:
        transaksi.append({"jenis": "jajanan", "total_bayar": total_jajanan})

    print("\nPemesanan dan pembayaran berhasil!")

def laporan_pendapatan():
    total = 0

    for data in transaksi:
        total = total + data["total_bayar"]

    print("=== LAPORAN PENDAPATAN ===")
    print("Jumlah tiket terjual:", sum(1 for data in transaksi if data.get("jenis") == "tiket"))
    print("Total pendapatan: Rp", total)



def menu_admin():
    while True:
        print("=== MENU ADMIN ===")
        print("1. Kelola film")
        print("2. Tambah jadwal")
        print("3. Lihat jadwal dan kursi tersedia")
        print("4. Hapus jadwal")
        print("5. Laporan pendapatan")
        print("6. Atur promo Buy 1 Get 1 per film")
        print("0. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            kelola_film()
        elif pilih == "2":
            tambah_jadwal()
        elif pilih == "3":
            lihat_jadwal()
        elif pilih == "4":
            hapus_jadwal()
        elif pilih == "5":
            laporan_pendapatan()
        elif pilih == "6":
            kelola_promo_film()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak tersedia!")




def menu_customer(username):
    while True:
        print("=== MENU CUSTOMER ===")
        print("1. Lihat film")
        print("2. Lihat jadwal dan kursi tersedia")
        print("3. Pesan tiket")
        print("0. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_film()
        elif pilih == "2":
            lihat_jadwal()
        elif pilih == "3":
            pesan_tiket(username)
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak tersedia!")




def main():
    while True:
        print("=== SISTEM PEMESANAN TIKET BIOSKOP ===")
        print("1. Login")
        print("2. Registrasi customer")
        print("0. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            username = login()

            if username is not None:
                if users[username]["role"] == "admin":
                    menu_admin()
                else:
                    menu_customer(username)

        elif pilih == "2":
            registrasi()

        elif pilih == "0":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak tersedia!")



if __name__ == "__main__":
    main()
