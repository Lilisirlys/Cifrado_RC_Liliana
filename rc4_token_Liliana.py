# ------------------------------------
# RC4 muy simplificado para el taller
# ------------------------------------

def rc4(key: bytes, data: bytes) -> bytes:
    # KSA: Key Scheduling Algorithm
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    # PRGA: Pseudo-Random Generation Algorithm
    i = j = 0
    resultado = bytearray()
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        resultado.append(byte ^ K)     # XOR = cifra/descifra
    return bytes(resultado)


if __name__ == "__main__":
    clave = b"mi_clave_secreta"
    mensaje = "Token de acceso para SECURELINK"
    datos = mensaje.encode("utf-8")

    # Cifrar
    cifrado = rc4(clave, datos)

    # Descifrar (RC4 es simétrico)
    descifrado = rc4(clave, cifrado)
    mensaje_recuperado = descifrado.decode("utf-8")

    print("Mensaje original:", mensaje)
    print("Token cifrado (hex):", cifrado.hex())
    print("Mensaje descifrado:", mensaje_recuperado)
