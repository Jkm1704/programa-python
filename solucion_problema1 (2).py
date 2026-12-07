# ============================================================
# Nombre del estudiante: Santiago Gallardo Sicacha
# Grupo: [Número de grupo]
# Programa: Ingeniería Multimedia
# Curso: Fundamentos de Programación (213022)
# Problema 1: Nivel de compromiso de sesiones de clientes
# ============================================================

# Constantes con las reglas de negocio
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz e imprime el ID y la clasificación."""
    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Clasificación'}")
    print("-" * 40)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel}")

    print("=" * 40)


def main():
    """Define la matriz de datos y genera el informe."""
    # [ID del cliente, duración en segundos, número de clics]
    sesiones = [
        ["C001", 250, 12],
        ["C002", 45, 10],
        ["C003", 120, 5],
        ["C004", 300, 2],
        ["C005", 180, 9],
        ["C006", 60, 3],
    ]
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
