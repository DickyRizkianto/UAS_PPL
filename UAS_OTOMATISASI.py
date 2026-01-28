import csv
from datetime import datetime

FILE_NAME = "data_tugas.csv"

def tambah_tugas(nama, mata_kuliah, deadline):
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([nama, mata_kuliah, deadline])
    print("Tugas berhasil ditambahkan.\n")

def cek_tugas():
    print("\n=== STATUS TUGAS MAHASISWA ===")
    try:
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                nama, matkul, deadline = row
                deadline_date = datetime.strptime(deadline, "%Y-%m-%d")
                hari_ini = datetime.now()
                sisa_hari = (deadline_date - hari_ini).days

                if sisa_hari < 0:
                    status = "❌ Terlambat"
                elif sisa_hari <= 3:
                    status = "⚠️ Hampir Deadline"
                else:
                    status = "✅ Aman"

                print(f"{nama} | {matkul} | Deadline: {deadline} | Status: {status}")
    except FileNotFoundError:
        print("Belum ada data tugas.")

def menu():
    while True:
        print("\n=== SISTEM OTOMATISASI TUGAS ===")
        print("1. Tambah Tugas")
        print("2. Cek Status Tugas")
        print("3. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama = input("Nama Tugas: ")
            matkul = input("Mata Kuliah: ")
            deadline = input("Deadline (YYYY-MM-DD): ")
            tambah_tugas(nama, matkul, deadline)

        elif pilihan == "2":
            cek_tugas()

        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")

menu()
