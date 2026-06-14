"""
Soal 2 - Client Komunikasi LAN (Tanpa Enkripsi)
"""

import socket


SERVER_IP = "127.0.0.1"   
PORT = 5000                  


def main():
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Menghubungkan ke server berdasarkan IP dan port
        client_socket.connect((SERVER_IP, PORT))
        print(f"[CLIENT] Terhubung ke server {SERVER_IP}:{PORT}")

        # Meminta input pesan dari pengguna
        message = input("Masukkan pesan yang akan dikirim: ")

        # Mengirim pesan ke server (encode string menjadi byte)
        client_socket.sendall(message.encode("utf-8"))
        print("[CLIENT] Pesan terkirim.")

        # Menerima balasan dari server
        response = client_socket.recv(1024)
        print(f"[CLIENT] Balasan dari server: {response.decode('utf-8')}")

    except ConnectionRefusedError:
        print("[CLIENT] Gagal terhubung. Pastikan server sudah berjalan dan IP/port benar.")
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
