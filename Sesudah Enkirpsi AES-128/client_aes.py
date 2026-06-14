"""
Soal 4 - Client Komunikasi LAN (AES-128-GCM)
Mata Kuliah: Network Programming & Administration
------------------------------------------------
Fungsi:
- Mengenkripsi pesan teks menggunakan AES-128-GCM sebelum dikirim.
- Mengirim ciphertext (bukan plaintext) ke server melalui jaringan LAN.
- Menampilkan balasan dari server.
"""

import socket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from key_config import AES_KEY  # kunci AES 128-bit (16 byte), lihat key_config.py

# ------------------------------------------------------------
# Konfigurasi client
# ------------------------------------------------------------
SERVER_IP = "127.0.0.1"   # Ganti dengan alamat IP komputer server di LAN
PORT = 5000


def encrypt_message(plaintext: str) -> bytes:
    """
    Mengenkripsi pesan menggunakan AES-128-GCM.

    Menghasilkan data dengan format:
        [ NONCE (12 byte) | CIPHERTEXT (n byte) | TAG (16 byte) ]

    - NONCE  : nilai acak unik untuk setiap pesan (Initialization Vector).
               Tidak rahasia, namun TIDAK BOLEH digunakan ulang dengan kunci yang sama.
    - CIPHERTEXT : hasil enkripsi dari plaintext, tampak seperti data acak.
    - TAG    : tag autentikasi (Authentication Tag) yang digunakan server
               untuk memverifikasi bahwa ciphertext tidak diubah (integritas pesan).
    """
    # Membuat nonce/IV acak sepanjang 12 byte (standar untuk AES-GCM)
    nonce = get_random_bytes(12)

    # Membuat objek cipher AES-128-GCM dengan kunci 16 byte dan nonce
    cipher = AES.new(AES_KEY, AES.MODE_GCM, nonce=nonce)

    # Mengenkripsi plaintext sekaligus menghasilkan tag autentikasi
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode("utf-8"))

    # Menggabungkan nonce + ciphertext + tag menjadi satu paket data
    return nonce + ciphertext + tag


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((SERVER_IP, PORT))
        print(f"[CLIENT-AES] Terhubung ke server {SERVER_IP}:{PORT}")

        message = input("Masukkan pesan yang akan dikirim: ")

        # Enkripsi pesan SEBELUM dikirim ke jaringan
        encrypted_packet = encrypt_message(message)

        print(f"[CLIENT-AES] Plaintext  : {message}")
        print(f"[CLIENT-AES] Ciphertext (hex, termasuk nonce+tag): {encrypted_packet.hex()}")

        # Mengirim data terenkripsi (BUKAN plaintext) ke server
        client_socket.sendall(encrypted_packet)
        print("[CLIENT-AES] Pesan terenkripsi terkirim.")

        # Menerima balasan dari server
        response = client_socket.recv(1024)
        print(f"[CLIENT-AES] Balasan dari server: {response.decode('utf-8')}")

    except ConnectionRefusedError:
        print("[CLIENT-AES] Gagal terhubung. Pastikan server sudah berjalan dan IP/port benar.")
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
