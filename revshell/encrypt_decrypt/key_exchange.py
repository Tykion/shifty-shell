from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend

def generate_dh_parameters():

    parameters = dh.generate_parameters(generator=2, key_size=2048, backend=default_backend())
    return parameters

def server_dh_exchange(conn): 

    parameters = generate_dh_parameters()
    params_bytes = parameters.parameter_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.ParameterFormat.PKCS3
    )

    conn.send(params_bytes)
    server_private_key = parameters.generate_private_key()
    server_public_key = server_private_key.public_key()
    server_public_bytes = server_public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    client_public_bytes = conn.recv(4096)
    client_public_key = serialization.load_pem_public_key(
        client_public_bytes,
        backend=default_backend()
    )

    conn.send(server_public_bytes)

    shared_secret = server_private_key.exchange(client_public_key)

    derived_key = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b'handshake data',
        backend=default_backend ()
    ).derive(shared_secret)

    return derived_key

def client_dh_exchange(sock):

    params_bytes = sock.recv(4096)
    parameters = serialization.load_pem_parameters(
        params_bytes, 
        backend=default_backend()
    )

    client_private_key = parameters.generate_private_key()
    client_public_key = client_private_key.public_key()
    client_public_bytes = client_public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    sock.send(client_public_bytes)
    server_public_bytes = sock.recv(4096)
    server_public_key = serialization.load_pem_public_key(
        server_public_bytes, 
        backend=default_backend()
    )

    shared_secret = client_private_key.exchange(server_public_key)

    derived_key = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=None,
        info=b'handshake data',
        backend=default_backend()
    ).derive(shared_secret)

    return derived_key