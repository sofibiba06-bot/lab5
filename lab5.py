def encode(text):
    ascii_values = [ord(c) for c in text]

    binaries = [format(a, "08b") for a in ascii_values]

    tripled = ''.join(bit * 3 for binary in binaries for bit in binary)

    return tripled


def decode(bits):
    triplets = [bits[i:i+3] for i in range(0, len(bits), 3)]

    corrected_bits = ''.join(max(t, key=t.count) for t in triplets)

    bytes_list = [corrected_bits[i:i+8] for i in range(0, len(corrected_bits), 8)]

    decoded_text = ''.join(chr(int(byte, 2)) for byte in bytes_list)

    return decoded_text

if __name__ == "__main__":
    text = "hey"
    encoded = encode(text)
    print("Encoded:", encoded)

    corrupted = list(encoded)
    corrupted[5] = '0' if corrupted[5] == '1' else '1'
    corrupted[40] = '0' if corrupted[40] == '1' else '1'
    corrupted = ''.join(corrupted)

    decoded = decode(corrupted)
    print("Decoded:", decoded)
