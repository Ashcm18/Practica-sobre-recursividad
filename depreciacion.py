def depreciacion(valor, tasa, años):

    if años < 0:
        print("Los años no pueden ser negativos")
        return

    if años == 0:
        return valor

    r = 1 - (tasa / 100)

    return depreciacion(valor, tasa, años - 1) * r


valor = float(input("Valor inicial: "))
tasa = float(input("Tasa de depreciación (%): "))
años = int(input("Años: "))

resultado = depreciacion(valor, tasa, años)

print(f"Valor residual: ${resultado:.2f}")