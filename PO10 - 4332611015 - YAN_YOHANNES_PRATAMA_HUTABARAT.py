# NAMA : YAN YOHANNES PRATAMA HUTABARAT
# NIM  : 4332611015
# KELAS: Kelas 1A Malam


# SOAL 1
# Tambahkan Pilihan "3. Cek Integrasi Berkas" ke menu,
# memakai fungsi hash berkas dari pekan IX.

import hashlib
import os

def main():
    while True:
        print("\n== TOOLKIT RKS ==")
        print("1. Cek port\n2. Hash\n3. Cek Integritas\n0. Keluar")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            jalankan_cek_port()
        elif pilih == "2":
            hash_ke_baseline(FILE_PORTS, FILE_BASELINE)
        elif pilih == "3":
            cek_integritas(FILE_PORTS, FILE_BASELINE)
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan tidak valid.")

PORT_BAHAYA = [21, 23, 3389]
FILE_PORTS = "ports.txt"
FILE_BASELINE = "baseline.txt"

def baca_ports(FILE_PORTS):
    daftar_port = []
    with open(FILE_PORTS, "r") as isi:
        for baris in isi:
            teks = baris.strip()
            if not teks:
                continue
            try:
                angka = int(teks)
                if 1 <= angka <= 65535:
                    daftar_port.append(angka)
                else:
                    print(f"Dilewati (di luar rentang 1-65535): {angka}")
            except ValueError:
                print(f"Dilewati (bukan angka): {teks}")
    return daftar_port


def cek_port(p):
    if p in PORT_BAHAYA:
        return "berisiko"
    return "aman"


def jalankan_cek_port():
    ada = os.path.exists(FILE_PORTS)
    print("ports.txt ada?", ada)
    if not ada:
        return

    daftar_port = baca_ports(FILE_PORTS)
    for p in daftar_port:
        print(p, cek_port(p))

# Soal 3
# Cari di cheat sheet cara menangani berkas yang tidak ada,
# lalu terapkan saat program memuat data (port.txt)
# Penerapan Cheat Sheet untuk menjawab soal nomor 3

def hitung_hash_file(nama_file, ukuran_blok: int = 65536) -> str:
    if not os.path.isfile(nama_file):
        raise FileNotFoundError(f"File '{nama_file}' tidak ditemukan.")

    hasher = hashlib.sha256()
    with open(nama_file, "rb") as f:
        while True:
            blok = f.read(ukuran_blok)
            if not blok:
                break
            hasher.update(blok)
    return hasher.hexdigest()


def hash_ke_baseline(nama_file_sumber=FILE_PORTS, nama_file_baseline=FILE_BASELINE):
    try:
        hasil_hash = hitung_hash_file(nama_file_sumber)
    except (FileNotFoundError, OSError) as err:
        print(f"Hasil hash: Gagal ({err})")
        print(f"Status simpan ke {nama_file_baseline}: Tidak berhasil")
        return

    print(f"Hasil hash ({nama_file_sumber}): {hasil_hash}")

    try:
        with open(nama_file_baseline, "w") as f:
            f.write(f"{hasil_hash}\n")
        print(f"Status simpan ke {nama_file_baseline}: Berhasil")
    except OSError as err:
        print(f"Status simpan ke {nama_file_baseline}: Tidak berhasil ({err})")


# Fitur ke 3 untuk menjawab soal nomor 1

def cek_integritas(nama_file_sumber=FILE_PORTS, nama_file_baseline=FILE_BASELINE):
    if not os.path.isfile(nama_file_baseline):
        print(f"File '{nama_file_baseline}' belum ada. Jalankan menu 2 terlebih dahulu.")
        print("Status integritas : Tidak dapat diperiksa")
        return

    try:
        hash_sekarang = hitung_hash_file(nama_file_sumber)
    except (FileNotFoundError, OSError) as err:
        print(f"Gagal menghitung hash '{nama_file_sumber}': {err}")
        print("Status integritas : Tidak dapat diperiksa")
        return

    try:
        with open(nama_file_baseline, "r") as f:
            hash_baseline = f.read().strip()
    except OSError as err:
        print(f"Gagal membaca '{nama_file_baseline}': {err}")
        print("Status integritas : Tidak dapat diperiksa")
        return

    print(f"Nama Berkas : {nama_file_sumber}")

    if hash_sekarang == hash_baseline:
        print(f"Status integritas : AMAN (file {nama_file_sumber} tidak berubah)")
    else:
        print(f"Status integritas: BERUBAH (isi file {nama_file_sumber} berbeda dari baseline)")


if __name__ == "__main__":
    main()