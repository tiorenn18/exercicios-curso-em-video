def somador(x, y, acumulador):
    """
    Procedimento que:
    - imprime a soma de x e y
    - adiciona essa soma ao acumulador (lista com 1 elemento)
    """
    s = x + y
    print(f"Soma de {x} + {y} = {s}")
    acumulador[0] += s  # modifica o valor dentro da lista mutável

def main():
    acumulado = [0]  # lista mutável para 'referência'
    while True:
        try:
            x = float(input("Digite o primeiro valor (negativo para sair): "))
            if x < 0:
                break
            y = float(input("Digite o segundo valor: "))
        except ValueError:
            print("Entrada inválida. Digite números.")
            continue

        somador(x, y, acumulado)

    print(f"\nTotal acumulado de todas as somas = {acumulado[0]}")

if __name__ == "__main__":
    main()