import socket
import sys


url = sys.argv[1]
portas_input = sys.argv[2]

# transforma a entrada de portas em lista de inteiros
portas = [int(p.strip()) for p in portas_input.split(',')]

for porta in portas:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)  # tempo de espera
    codigo = sock.connect_ex((url, porta))

    if codigo == 0:
        print(f"Porta: {porta} | Status: Aberta (código {codigo})")
    else:
        print(f"Porta: {porta} | Status: Fechada (código {codigo})")

    sock.close()
