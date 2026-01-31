import time
import socket
print(r""".____       _____    _______                                                     
|    |     /  _  \   \      \     ______ ____ _____    ____   ____   ___________ 
|    |    /  /_\  \  /   |   \   /  ___// ___\\__  \  /    \ /    \_/ __ \_  __ \
|    |___/    |    \/    |    \  \___ \\  \___ / __ \|   |  \   |  \  ___/|  | \/
|_______ \____|__  /\____|__  / /____  >\___  >____  /___|  /___|  /\___  >__|   
        \/       \/         \/       \/     \/     \/     \/     \/     \/       """)
def is_ip_online(ip, timeout=2):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        # Port 80 is chosen because most devices respond even if closed
        result = sock.connect_ex((ip, 80))

        sock.close()

        # If host exists on network, connect_ex will NOT timeout
        return result == 0 or result == 111 or result == 10061

    except socket.error:
        return False


# ip = "192.168.0.1"
ip_list = []

for i in range(99, 120):
    ip_list.append(f"192.168.0.{i}")
# print(f"ip list......\n{ip_list}")
print("[*] scanning started......\n")
for ip_ in ip_list:
    if is_ip_online(ip_):
        print(f"[*] {ip_} is online...")
        # time.sleep(0.001)
    else:
        print(f"[*] {ip_} failed")
        # print(ip_, "is OFFLINE")
