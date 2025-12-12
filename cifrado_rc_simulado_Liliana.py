# cifrado_rc_simulado.py

# --- Funciones de rotación de 32 bits --- #
def rotar_izquierda_32(x, n):
    """Rota x n bits a la izquierda (32 bits)."""
    return ((x << n) & 0xFFFFFFFF) | (x >> (32 - n))


def rotar_derecha_32(x, n):
    """Rota x n bits a la derecha (32 bits)."""
    return (x >> n) | ((x << (32 - n)) & 0xFFFFFFFF)


# --- Parámetros de "clave" (simulados) --- #
CLAVE1 = 0xA3B1C2D3  # solo un número para usar con XOR
CLAVE2 = 0x1F2E3D4C  # otro número para suma


def cifrar_bloque_4bytes(bloque_bytes):
    """
    Cifra un bloque de 4 bytes (32 bits) usando:
    - XOR con CLAVE1
    - Rotación izquierda
    - Suma con CLAVE2
    - Otra rotación
    Esto NO es RC5/RC6 real, solo una simulación de estilo.
    """
    # Convertir los 4 bytes en un entero de 32 bits (little endian)
    valor = int.from_bytes(bloque_bytes, byteorder='little')

    # Ronda 1: XOR + rotación
    valor = valor ^ CLAVE1
    valor = rotar_izquierda_32(valor, 5)

    # Ronda 2: suma + rotación
    valor = (valor + CLAVE2) & 0xFFFFFFFF
    valor = rotar_izquierda_32(valor, 3)

    # Devolver el entero cifrado como 4 bytes de nuevo
    return valor.to_bytes(4, byteorder='little')


def cifrar_archivo_entrada(nombre_entrada, nombre_salida):
    # Leer todo el archivo como bytes
    with open(nombre_entrada, "rb") as f:
        datos = f.read()

    # Definir tamaño de bloque (4 bytes = 32 bits)
    tam_bloque = 4

    # Si el tamaño no es múltiplo de 4, rellenar con espacios (0x20)
    resto = len(datos) % tam_bloque
    if resto != 0:
        padding = tam_bloque - resto
        datos += b' ' * padding  # relleno con espacios

    bloques_cifrados = bytearray()

    # Procesar de 4 en 4 bytes
    for i in range(0, len(datos), tam_bloque):
        bloque = datos[i:i + tam_bloque]
        bloque_cifrado = cifrar_bloque_4bytes(bloque)
        bloques_cifrados.extend(bloque_cifrado)

    # Guardar resultado en nuevo archivo
    with open(nombre_salida, "wb") as f:
        f.write(bloques_cifrados)

    print(f"Cifrado completado. Archivo generado: {nombre_salida}")


if __name__ == "__main__":
    # Nombres de archivos (puedes cambiarlos si quieres)
    archivo_entrada = "entrada.txt"
    archivo_salida = "salida_cifrada.bin"  # puede ser .bin o .txt

    cifrar_archivo_entrada(archivo_entrada, archivo_salida)
