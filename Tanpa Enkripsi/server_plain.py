"""
Soal 2 - Server Komunikasi LAN (Tanpa Enkripsi)
"""

import socket
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5000        


def main():
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

   
    server_socket.bind((HOST, PORT))

    # Mulai mendengarkan koneksi masuk (maksimal 5 antrean koneksi)
    server_socket.listen(5)

    print(f"[SERVER] Berjalan di {HOST}:{PORT}")
    print("[SERVER] Menunggu koneksi dari client...\n")

    try:
        while True:
            # Menerima koneksi baru dari client
            # conn  : objek socket untuk komunikasi dengan client tersebut
            # addr  : tuple (ip_client, port_client)
            conn, addr = server_socket.accept()

            with conn:
                client_ip, client_port = addr
                print(f"[KONEKSI BARU] Client terhubung dari {client_ip}:{client_port}")

                # Menerima data dari client (maksimal 1024 byte)
                data = conn.recv(1024)

                if data:
                    # Mengubah byte menjadi string (decode)
                    message = data.decode("utf-8")

                    # Mencatat waktu pesan diterima
                    waktu_terima = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    # Menampilkan informasi pesan yang diterima
                    print("------------------------------------------------")
                    print(f"Alamat IP Client : {client_ip}")
                    print(f"Port Client      : {client_port}")
                    print(f"Waktu Terima     : {waktu_terima}")
                    print(f"Isi Pesan        : {message}")
                    print("------------------------------------------------\n")

                    # Mengirim balasan konfirmasi ke client
                    balasan = "Pesan diterima oleh server"
                    conn.sendall(balasan.encode("utf-8"))

    except KeyboardInterrupt:
        print("\n[SERVER] Dihentikan oleh pengguna (Ctrl+C).")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
