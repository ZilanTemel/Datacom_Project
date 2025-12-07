#!/usr/bin/env python3
import socket
import threading
import argparse
import random
from corruptions import random_corruption

def handle_client(conn, addr, forward_host, forward_port, error_rate: float):
    print(f"[+] Connection received: {addr}")
    data = conn.recv(4096)
    if not data:
        conn.close()
        return

    packet = data.decode('utf-8', errors='ignore')
    print("    Incoming packet:", packet)

    try:
        text, method, control = packet.split("|", 2)
    except ValueError:
        print("    Invalid packet format.")
        conn.close()
        return

    if random.random() < error_rate:
        corrupted_text = random_corruption(text)
        print("    ** Corrupted text:", corrupted_text)
    else:
        corrupted_text = text
        print("    (No error injected)")

    corrupted_packet = f"{corrupted_text}|{method}|{control}"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s2:
        s2.connect((forward_host, forward_port))
        s2.sendall(corrupted_packet.encode('utf-8'))

    print("    Packet forwarded:", corrupted_packet)
    conn.close()

def main():
    parser = argparse.ArgumentParser(description="Server Corruptor")
    parser.add_argument('--listen-host', required=True)
    parser.add_argument('--listen-port', type=int, required=True)
    parser.add_argument('--forward-host', required=True)
    parser.add_argument('--forward-port', type=int, required=True)
    parser.add_argument('--error-rate', type=float, default=0.5)
    args = parser.parse_args()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((args.listen_host, args.listen_port))
        s.listen()
        print(f"Server listening at {args.listen_host}:{args.listen_port} → forwarding to {args.forward_host}:{args.forward_port}")

        while True:
            conn, addr = s.accept()
            threading.Thread(
                target=handle_client,
                args=(conn, addr, args.forward_host, args.forward_port, args.error_rate),
                daemon=True
            ).start()

if __name__ == '__main__':
    main()
