import sys
import time
import re

# Efek mengetik agar tampilan seperti chatbot asli
def ketik(teks, delay=0.02):
    for char in teks:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Warna
RESET = "\033[0m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"

# Tampilan header
print(BLUE + "╔══════════════════════════════════════╗")
print("║         🤖 CHATBOT SAMPAH 1.0        ║")
print("╚══════════════════════════════════════╝" + RESET)
ketik(GREEN + "Saya bisa membantu mengenali jenis sampah." + RESET)
ketik(YELLOW + "Ketik 'exit' untuk keluar.\n" + RESET)

# Tanya nama
nama_pengguna = input("Halo! Siapa nama Anda? ")
ketik(GREEN + f"Senang bertemu denganmu, {nama_pengguna}! 😊\n" + RESET)

# Database
jenis_sampah = {
    "daun": "Organik", "sisa makanan": "Organik", "nasi": "Organik", "kulit buah": "Organik",
    "sayur": "Organik", "ikan busuk": "Organik", "kertas tisu": "Organik", "ampas kopi": "Organik",
    "kulit telur": "Organik", "kayu": "Organik", "rumput": "Organik", "bunga layu": "Organik",

    "botol": "Anorganik", "plastik": "Anorganik", "kaleng": "Anorganik", "kaca": "Anorganik",
    "styrofoam": "Anorganik", "besi": "Anorganik", "baterai": "Anorganik", "sandal jepit": "Anorganik",
    "komponen elektronik": "Anorganik", "sedotan plastik": "Anorganik", "kemasan sachet": "Anorganik"
}

# Fungsi untuk mengambil kata kunci dari kalimat
def ekstrak_item(teks):
    teks = teks.lower()
    teks = re.sub(r"[^\w\s]", "", teks)  # hapus tanda baca

    pola = r"(?:apa|termasuk)?\s*(?:sampah)?\s*(.+)"
    return teks.replace("termasuk sampah apa", "").replace("sampah apa", "").strip()

while True:
    tanya = input(YELLOW + f"{nama_pengguna}: " + RESET).lower().strip()

    if tanya == "exit":
        ketik(GREEN + f"Terima kasih sudah belajar bersama saya, {nama_pengguna}! 👋" + RESET)
        break

    # Cek apakah input persis nama item
    if tanya in jenis_sampah:
        jenis = jenis_sampah[tanya]
        ketik(CYAN + f"Bot: '{tanya}' termasuk sampah **{jenis}**." + RESET)
        continue

    # Cek format “X termasuk sampah apa”
    if "sampah apa" in tanya:
        item = ekstrak_item(tanya)

        if item in jenis_sampah:
            ketik(CYAN + f"Bot: '{item}' termasuk sampah **{jenis_sampah[item]}**." + RESET)
        else:
            ketik(RED + "Bot: Maaf, saya belum mengetahui jenis sampah itu." + RESET)
        continue

    # Jika tidak dikenali
    ketik(RED + "Bot: Saya hanya bisa menjawab jenis sampah." + RESET)
    ketik(YELLOW + "Coba tanya contoh: 'plastik termasuk sampah apa?'\n" + RESET)
