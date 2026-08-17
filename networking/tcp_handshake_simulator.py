import time

def main():
    print("\n=== TCP 3-WAY HANDSHAKE ===\n")
    
    print("[CLIENT] Sending SYN to SERVER...")
    time.sleep(0.5)
    
    print("[SERVER] Received SYN. Sending SYN-ACK...")
    time.sleep(0.5)
    
    print("[CLIENT] Received SYN-ACK. Sending ACK...")
    time.sleep(0.5)
    
    print("\n CONNECTION ESTABLISHED!")
    print(" TCP Handshake Complete.\n")

if __name__ == "__main__":
    main()
