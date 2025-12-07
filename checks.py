import binascii

def parity_bit(data: bytes, mode: str = 'even') -> str:
    total_ones = sum(bin(byte).count('1') for byte in data)
    if mode.lower() == 'even':
        return '0' if total_ones % 2 == 0 else '1'
    else:
        return '1' if total_ones % 2 == 0 else '0'

def two_dim_parity(data: bytes, cols: int = 8, mode: str = 'even') -> str:
    bits = ''.join(f"{byte:08b}" for byte in data)
    rows = (len(bits) + cols - 1) // cols
    bits = bits.ljust(rows * cols, '0')
    matrix = [bits[i*cols:(i+1)*cols] for i in range(rows)]

    row_parities = []
    for row in matrix:
        ones = row.count('1')
        if mode == 'even':
            row_parities.append('0' if ones % 2 == 0 else '1')
        else:
            row_parities.append('1' if ones % 2 == 0 else '0')

    col_parities = []
    for c in range(cols):
        ones = sum(1 for r in matrix if r[c] == '1')
        if mode == 'even':
            col_parities.append('0' if ones % 2 == 0 else '1')
        else:
            col_parities.append('1' if ones % 2 == 0 else '0')

    return ''.join(row_parities) + ''.join(col_parities)

def crc16(data: bytes) -> str:
    poly = 0x1021
    reg = 0xFFFF
    for byte in data:
        reg ^= (byte << 8)
        for _ in range(8):
            if reg & 0x8000:
                reg = ((reg << 1) & 0xFFFF) ^ poly
            else:
                reg = (reg << 1) & 0xFFFF
    return f"{reg:04X}"

def crc32(data: bytes) -> str:
    return f"{binascii.crc32(data) & 0xFFFFFFFF:08X}"

def internet_checksum(data: bytes) -> str:
    if len(data) % 2 == 1:
        data += b'\x00'
    s = 0
    for i in range(0, len(data), 2):
        w = (data[i] << 8) + data[i+1]
        s = s + w
    s = (s >> 16) + (s & 0xFFFF)
    s = s + (s >> 16)
    return f"{~s & 0xFFFF:04X}"

def hamming_8bit_block(data: bytes) -> str:
    return crc32(data)
