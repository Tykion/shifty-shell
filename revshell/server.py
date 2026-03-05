import socket
import base64
import sys
from encrypt_decrypt.encrypt import *
from encrypt_decrypt.decrypt import *
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from encrypt_decrypt.key_exchange import server_dh_exchange

s = None
host = ''
port = 9999

def socket_create():
    try:
        global host, port, s
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    except socket.error as msg:
        print(f"Error creating a socket: {msg}")

def socket_bind():
    try:
        global host, port, s
        print(f"Binding socket to port: {port}")
        s.bind((host, port))
        s.listen(5) # number of bad connections it will take to refuse a connection
    except socket.error as msg:
        print(f"Error binding the socket: {msg} \nRetrying...")
        socket_bind()

def socket_accept():
    conn, address = s.accept()
    print(f"Connection has been established | IP {address[0]} | Port {address[1]}")
    print("Exchanging key...")
    session_key = server_dh_exchange(conn)
    print("Session key: ", session_key)
    print("Key ready.")
    
    send_commands(conn, session_key)
    conn.close()

def send_commands(conn, session_key):
    while True:
        try:
            cmd = input(" ")

            if cmd == 'quit':
                encrypted_cmd = encrypt_data('exit', session_key)
                conn.send(encrypted_cmd)
                conn.close()
                s.close()
                print("Connection closed")
                sys.exit(0)

            if len(cmd) > 0:
                encrypted_cmd = encrypt_data(cmd, session_key)
                conn.send(encrypted_cmd)
                encrypted_response = conn.recv(8192)

                if not encrypted_response:
                    print("No response")
                    continue

                client_response = decrypt_data(encrypted_response, session_key)
                print(client_response, end="")

        except KeyboardInterrupt:
            print("Interrupted by key combination")
            conn.close()
            s.close()
            sys.exit(0)

        except Exception as e:
            print(e)
            break

def main():
    socket_create()
    socket_bind()
    socket_accept()

main()

 