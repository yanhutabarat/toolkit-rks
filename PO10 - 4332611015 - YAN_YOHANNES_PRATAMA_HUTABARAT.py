# NAMA : YAN YOHANNES PRATAMA HUTABARAT
# NIM  : 4332611015
# KELAS: Kelas 1A Malam


# SOAL 1
# Tambahkan Pilihan "3. Cek Integrasi Berkas" ke menu,
# memakai fungsi hash berkas dari pekan IX.

import os

def main():
    while True:
        print("\n== TOOLKIT RKS ==")
        print("1. Cek port\n2. Hash\n0. Keluar")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            jalankan_cek_port()
        elif pilih == "2":
            print("-> menu hash")
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan tidak valid.")

PORT_BAHAYA = [21, 23, 3389]
FILE_PORTS = "ports.txt"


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


if __name__ == "__main__":
    main()