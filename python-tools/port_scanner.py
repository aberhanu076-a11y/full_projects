import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        sock.close()
        return port, result == 0
    except:
        return port, False

def scan_ports(ip, ports, workers=50):
    print(f"\n Scanning {ip} with {workers} threads...")
    print(f" Total ports: {len(ports)}\n")
    
    open_ports = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(scan_port, ip, port): port for port in ports}
        for future in futures:
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)
                print(f" Port {port} is OPEN")
    
    print(f"\nFound {len(open_ports)} open ports")
    return open_ports

def parse_ports(port_string):
    ports = []
    if '-' in port_string:
        start, end = port_string.split('-')
        ports = list(range(int(start), int(end) + 1))
    elif ',' in port_string:
        ports = [int(p.strip()) for p in port_string.split(',')]
    else:
        ports = [int(port_string)]
    return ports

def main():
    parser = argparse.ArgumentParser(description="Multi-threaded Port Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("-p", "--ports", default="1-1024", help="Port range (e.g., 20-80, 22,80,443)")
    parser.add_argument("-w", "--workers", type=int, default=50, help="Number of threads")
    args = parser.parse_args()
    
    try:
        ip = socket.gethostbyname(args.target)
    except:
        ip = args.target
    
    ports = parse_ports(args.ports)
    scan_ports(ip, ports, args.workers)

if __name__ == "__main__":
    main()