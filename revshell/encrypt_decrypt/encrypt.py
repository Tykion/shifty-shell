from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

def encrypt_data(plaintext, key):

    if isinstance(plaintext, str):
        plaintext = plaintext.encode('utf-8')
    
    cipher = AES.new(key, AES.MODE_CBC)
    
    padded_data = pad(plaintext, AES.block_size)
    ciphertext = cipher.encrypt(padded_data)

    encrypted = cipher.iv + ciphertext

    return base64.b64encode(encrypted)
