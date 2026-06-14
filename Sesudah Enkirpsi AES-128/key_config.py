"""
key_config.py
File konfigurasi kunci AES-128 yang digunakan oleh server_aes.py dan client_aes.py.

"""

# Kunci AES-128 (16 byte = 128 bit).
# CONTOH SAJA - ganti dengan kunci acak Anda sendiri sebelum digunakan,
# dan JANGAN tampilkan nilai asli kunci ini di video presentasi.
AES_KEY = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
