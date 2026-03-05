from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

def decrypt_data(ciphertext, key):

    encrypted = base64.b64decode(ciphertext)

    iv = encrypted[:16]
    actual_ciphertext = encrypted[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(actual_ciphertext)
    decrypted = unpad(decrypted_padded, AES.block_size)
    
    return decrypted.decode('utf-8')


