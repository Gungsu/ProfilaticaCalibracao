import socket

# Substitua pelo IP IPv4 do SEU COMPUTADOR WINDOWS
MEU_IP_WINDOWS = '10.65.77.12' 

msg = (
    'M-SEARCH * HTTP/1.1\r\n'
    'HOST: 239.255.255.250:1900\r\n'
    'MAN: "ssdp:discover"\r\n'
    'MX: 3\r\n'
    'ST: upnp:rootdevice\r\n'
    '\r\n'
).encode('utf-8')

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
s.settimeout(5)

# 1. Força o Windows a escutar respostas na placa certa
s.bind((MEU_IP_WINDOWS, 0)) 
# 2. Força o Windows a enviar o Multicast pela placa certa
s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(MEU_IP_WINDOWS))

print(f"\n[+] Buscando na rede pela interface {MEU_IP_WINDOWS} (Aguarde 5s)...\n")
s.sendto(msg, ('239.255.255.250', 1900))

try:
    while True:
        data, addr = s.recvfrom(2048)
        # Imprime só a primeira linha para não poluir muito a tela
        print(f"Recebido do IP {addr[0]}: {data.splitlines()[0].decode('utf-8')}")
except socket.timeout:
    print("\n[!] Busca finalizada.")