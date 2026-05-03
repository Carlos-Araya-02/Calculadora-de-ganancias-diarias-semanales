# Programa creado por Carlos Araya

def main():
    gananciasDiarias = []
    for dia in range(1, 8):
        ganancias = float(input(f"Ingrese las ganancias para el día {dia}: "))
        gananciasDiarias.append(ganancias)

    totalGanado = sum(gananciasDiarias)
    gananciasMaximo = gananciasDiarias.index(max(gananciasDiarias)) + 1

    print(f"\nTotal ganado en la semana: ${totalGanado:.2f}")
    print(f"Día con más ganancias: Día {gananciasMaximo}")


if __name__ == "__main__":
    while True:
        main()
        respuesta = input("¿Desea realizar otra consulta? (Sí/No): ")
        if respuesta.lower() != "si":
            break
