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
    parser = argparse.ArgumentParser(description="Client 1 - Data Sender")
    parser.add_argument('--server-host', required=True)
    parser.add_argument('--server-port', type=int, required=True)
    parser.add_argument('--method', required=True, choices=METHODS.keys(),
                        help="PARITY, 2DPARITY, CRC16, CRC32, CHECKSUM, HAMMING")
    args = parser.parse_args()

    text = input("Enter text to send: ")
    data = text.encode('utf-8')

    control = METHODS[args.method](data)
    packet = f"{text}|{args.method}|{control}"

    print("Packet sent:", packet)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((args.server_host, args.server_port))
        s.sendall(packet.encode('utf-8'))
    print("Transmission complete.")

if __name__ == '__main__':
    main()
