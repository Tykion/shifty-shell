ip_port = '192.168.8.134:9999' # change it to your local ip, dont change port


key = 0x42 # has to match what the client has
encoded = [ord(c) ^ key for c in ip_port]

print(f'OBF_CONF = {encoded}')