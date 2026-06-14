"""
Soal 4 - Server Komunikasi LAN (AES-128-GCM)
"""

import socket
from datetime import datetime
from Crypto.Cipher import AES
from key_config import AES_KEY  # kunci AES 128-bit (16 byte), lihat key_config.py


HOST = "0.0.0.0"
PORT = 5000


NONCE_SIZE = 12


TAG_SIZE = 16


def decrypt_message(data: bytes) -> str:
   
    nonce = data[:NONCE_SIZE]
    tag = data[-TAG_SIZE:]
    ciphertext = data[NONCE_SIZE:-TAG_SIZE]

    # Membuat objek cipher AES-128-GCM dengan kunci dan nonce yang sama
    # seperti yang digunakan oleh client saat enkripsi.
    cipher = AES.new(AES_KEY, AES.MODE_GCM, nonce=nonce)

    # decrypt_and_verify akan melempar ValueError jika tag tidak valid,
    # artinya ciphertext telah diubah atau kunci/nonce tidak sesuai.
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)

    return plaintext.decode("utf-8")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print(f"[SERVER-AES] Berjalan di {HOST}:{PORT}")
    print("[SERVER-AES] Menunggu koneksi dari client...\n")

    try:
        while True:
            conn, addr = server_socket.accept()

            with conn:
                client_ip, client_port = addr
                print(f"[KONEKSI BARU] Client terhubung dari {client_ip}:{client_port}")

                # Menerima data terenkripsi dari client
                data = conn.recv(2048)

                if data:
                    waktu_terima = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    print("------------------------------------------------")
                    print(f"Alamat IP Client : {client_ip}")
                    print(f"Port Client      : {client_port}")
                    print(f"Waktu Terima     : {waktu_terima}")
                    print(f"Ciphertext (hex) : {data.hex()}")

                    try:
                        # Pesan asli hanya ditampilkan jika dekripsi
                        # DAN verifikasi tag autentikasi berhasil.
                        plaintext = decrypt_message(data)
                        print(f"Pesan (dekripsi) : {plaintext}")
                        balasan = "Pesan diterima dan berhasil didekripsi"

                    except ValueError:
                        # Tag autentikasi tidak valid -> pesan ditolak,
                        # bisa jadi karena ciphertext diubah (tampering)
                        # atau kunci/nonce tidak sesuai.
                        print("Pesan (dekripsi) : GAGAL - tag autentikasi tidak valid")
                        balasan = "Pesan ditolak: verifikasi autentikasi gagal"

                    print("------------------------------------------------\n")
                    conn.sendall(balasan.encode("utf-8"))

    except KeyboardInterrupt:
        print("\n[SERVER-AES] Dihentikan oleh pengguna (Ctrl+C).")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
