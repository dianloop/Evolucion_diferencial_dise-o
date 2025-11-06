def funcion_objetivo(x, y, z):
    """Evalúa F(x, y, z) = x² + y³ + z⁴"""
    return x**2 + y**3 + z**4


def calcular_fitness(poblacion):
    """Calcula F(x,y,z) para cada individuo"""
    return [funcion_objetivo(x, y, z) for (x, y, z) in poblacion]


def aplicar_mutacion(v1, v2, v3, mu):
    """Aplica Wi = V1 + μ (V2 - V3)"""
    return (
        round(v1[0] + mu * (v2[0] - v3[0]), 4),
        round(v1[1] + mu * (v2[1] - v3[1]), 4),
        round(v1[2] + mu * (v2[2] - v3[2]), 4)
    )


def ejecutar_generacion(poblacion, mu, minimizar=True):
    """Ejecuta una generación completa siguiendo el orden de selección fijo"""
    salida = ""
    nueva_poblacion = []
    fitness = calcular_fitness(poblacion)

    salida += "──────────────────────────────────────────────\n"
    salida += "Vector de Fitness inicial:\n"
    for i, f in enumerate(fitness):
        salida += f"  Individuo {i+1}: {poblacion[i]} → F = {f:.4f}\n"

    # Orden fijo de selección, como el procedimiento manual
    combinaciones = [
        (1, 2, 3),
        (0, 2, 3),
        (0, 1, 3),
        (0, 1, 2)
    ]

    for i in range(len(poblacion)):
        obj = poblacion[i]
        idx_v1, idx_v2, idx_v3 = combinaciones[i]
        v1, v2, v3 = poblacion[idx_v1], poblacion[idx_v2], poblacion[idx_v3]

        salida += f"\n\nPaso {i+1} — Individuo objetivo Vi = {obj}\n"
        salida += "Aplicando la fórmula: Wi = V1 + μ (V2 - V3)\n"
        salida += f"  V1 = {v1}\n"
        salida += f"  V2 = {v2}\n"
        salida += f"  V3 = {v3}\n"

        wi = aplicar_mutacion(v1, v2, v3, mu)
        fwi = funcion_objetivo(*wi)
        fi = fitness[i]

        salida += f"  Wi = {wi}\n"
        salida += f"  F(Vi) = {fi:.4f}\n"
        salida += f"  F(Wi) = {fwi:.4f}\n"

        if minimizar:
            if fwi < fi:
                salida += "  Wi mejora (menor fitness). Se reemplaza.\n"
                nueva_poblacion.append(wi)
            else:
                salida += "  No mejora. Se conserva Vi.\n"
                nueva_poblacion.append(obj)
        else:
            if fwi > fi:
                salida += "  Wi mejora (mayor fitness). Se reemplaza.\n"
                nueva_poblacion.append(wi)
            else:
                salida += "  No mejora. Se conserva Vi.\n"
                nueva_poblacion.append(obj)

    return nueva_poblacion, salida
