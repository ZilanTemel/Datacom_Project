#!/usr/bin/env python3
import socket
import argparse
from checks import parity_bit, two_dim_parity, crc16, crc32, internet_checksum, hamming_8bit_block

METHODS = {
    'PARITY': lambda b: parity_bit(b, mode='even'),
    '2DPARITY': lambda b: two_dim_parity(b, cols=8, mode='even'),
    'CRC16': lambda b: crc16(b),
    'CRC32': lambda b: crc32(b),
    'CHECKSUM': lambda b: internet_checksum(b),
    'HAMMING': lambda b: hamming_8bit_block(b),
}

def main():
    parser = argparse.ArgumentParser(description="Client 2 - Receiver & Checker")
    parser.add_argument('--host', required=True)
    parser.add_argument('--port', type=int, required=True)
    args = parser.parse_args()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((args.host, args.port))
        s.listen()
        print(f"Receiver listening at {args.host}:{args.port}...")

        conn, addr = s.accept()
        with conn:
            data = conn.recv(4096)
            packet = data.decode('utf-8', errors='ignore')
            print("Received packet:", packet)

            try:
                text, method, incoming_control = packet.split("|", 2)
            except ValueError:
                print("Invalid packet format.")
                return

            data_bytes = text.encode('utf-8')
            func = METHODS.get(method)
            if not func:
                print("Unsupported method:", method)
                return
            computed_control = func(data_bytes)

            print("Received Data  :", text)
            print("Method         :", method)
            print("Sent CheckBits :", incoming_control)
            print("Computed Bits  :", computed_control)
            if computed_control == incoming_control:
                print("Status         : DATA CORRECT")
            else:
                print("Status         : DATA CORRUPTED")

if __name__ == '__main__':
    main()
