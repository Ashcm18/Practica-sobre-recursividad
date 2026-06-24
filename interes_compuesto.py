def interes_compuesto(capital, tasa, años):

    if años == 0:
        return capital

    i = tasa / 100

    return interes_compuesto(capital, tasa, años - 1) * (1 + i)


capital = float(input("Capital inicial: "))
tasa = float(input("Tasa de interés (%): "))
años = int(input("Años: "))

resultado = interes_compuesto(capital, tasa, años)

print(f"Monto acumulado: ${resultado:.2f}")