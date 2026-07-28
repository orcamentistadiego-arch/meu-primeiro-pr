import sys


def calcular_preco_venda(custo: float, margem_percentual: float) -> float:
    """Calcula o preço de venda a partir do custo e da margem de markup desejada."""
    return custo / (1 - margem_percentual / 100)


def main() -> None:
    if len(sys.argv) != 3:
        print("Uso: python markup.py <custo> <margem_percentual>")
        sys.exit(1)

    custo = float(sys.argv[1])
    margem = float(sys.argv[2])
    preco = calcular_preco_venda(custo, margem)
    print(f"Preço de venda: {preco:.2f}")


if __name__ == "__main__":
    main()
