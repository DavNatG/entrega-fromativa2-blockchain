
import sys
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes


KEY_SIZE = 16 
BLOCK_SIZE = 16

def get_key():
    try:
        with open("key.bin", "rb") as f:
            return f.read()
    except FileNotFoundError:
        key = get_random_bytes(KEY_SIZE)
        with open("key.bin", "wb") as f:
            f.write(key)
        return key

def encrypt(filename):
    key = get_key()
    cipher = AES.new(key, AES.MODE_ECB)
    
    with open(filename, 'rb') as f:
        data = f.read()
    
    # Rellenamos el texto para que sea múltiplo de 16 bytes
    ciphertext = cipher.encrypt(pad(data, BLOCK_SIZE))
    
    with open(filename + ".enc", 'wb') as f:
        f.write(ciphertext)
    print(f"Archivo cifrado: {filename}.enc")

def decrypt(filename):
    key = get_key()
    cipher = AES.new(key, AES.MODE_ECB)
    
    with open(filename, 'rb') as f:
        ciphertext = f.read()
    
    # Desciframos y quitamos el relleno
    data = unpad(cipher.decrypt(ciphertext), BLOCK_SIZE)
    
    with open(filename.replace(".enc", "_ok.txt"), 'wb') as f:
        f.write(data)
    print(f"Archivo descifrado: {filename.replace('.enc', '_ok.txt')}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: entrega2.py [cifrar/descifrar] [archivo]")
    else:
        cmd = sys.argv[1]
        target = sys.argv[2]
        if cmd == "cifrar": encrypt(target)
        if cmd == "descifrar": decrypt(target)