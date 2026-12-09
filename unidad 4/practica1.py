def convertir_minutos_a_horas(minutos):
    return minutos / 60


def main():
    try:
        entrada = input("Ingresa la cantidad de minutos: ")
        minutos = float(entrada)

        if minutos < 0:
            raise ValueError("La cantidad de minutos no puede ser negativa.")

    except ValueError as error:
        print(f"Error de entrada: {error}")

    else:
        horas = convertir_minutos_a_horas(minutos)
        print(f"{minutos} minutos equivalen a {horas:.2f} horas.")

    finally:
        print("Proceso de conversión finalizado.")


if __name__ == "__main__":
    main()
