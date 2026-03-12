import sys

def exponenciacion_modular(base, exponente, modulo):
    # Convertir el exponente a binario
    binario = bin(exponente)[2:]
    print("Exponente en binario:", binario)

    resultado = 1
    base = base % modulo

    for bit in binario:
        resultado = (resultado * resultado) % modulo
        if bit == '1':
            resultado = (resultado * base) % modulo

    return resultado


# Leer argumentos desde la terminal
base = int(sys.argv[1])
exponente = int(sys.argv[2])
modulo = int(sys.argv[3])

resultado = exponenciacion_modular(base, exponente, modulo)

print(f"Resultado de {base}^{exponente} mod {modulo} = {resultado}")