# ============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# Autor: Natalia Rojas Bayona
# Grupo: 213022A_2204
# ============================================================

# ---------- DATOS INICIALES ----------
# Matriz: [Título, Año de lanzamiento, Calificación (1-10), Género]
catalogo = [
    ["Interestelar",            2014, 9,  "Ciencia ficción"],
    ["El Padrino",              1972, 10, "Drama"],
    ["Inception",               2010, 9,  "Ciencia ficción"],
    ["Toy Story",               1995, 8,  "Animación"],
    ["Parásitos",               2019, 9,  "Drama"],
    ["Dune",                    2021, 8,  "Ciencia ficción"],
    ["El Señor de los Anillos", 2001, 9,  "Fantasía"]
]

# ---------- CONSTANTES (criterios) ----------
UMBRAL_CALIFICACION = 8      # calificación mínima
ANIO_LIMITE = 2010           # año mínimo de lanzamiento


# ---------- MÓDULO / FUNCIÓN ----------
def contar_titulos_populares(matriz, umbral, anio_limite):
    """
    Recorre la matriz y cuenta los títulos que cumplen
    simultáneamente: calificación >= umbral Y año >= anio_limite.
    Devuelve el número total de títulos que cumplen los criterios.
    """
    contador = 0
    print("\nTítulos que cumplen ambos criterios:")
    print("-" * 55)

    for fila in matriz:
        titulo       = fila[0]
        anio         = fila[1]
        calificacion = fila[2]

        # Condición doble: calificación Y año
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
            print(f"  ✔ {titulo} ({anio}) - Calificación: {calificacion}")

    return contador


# ---------- PROGRAMA PRINCIPAL ----------
if __name__ == "__main__":
    print("=" * 55)
    print("     INFORME DE LA VIDEOTECA DIGITAL")
    print(f"  Criterios: Calificación >= {UMBRAL_CALIFICACION}")
    print(f"             Año >= {ANIO_LIMITE}")
    print("=" * 55)

    total = contar_titulos_populares(catalogo, UMBRAL_CALIFICACION, ANIO_LIMITE)

    print("-" * 55)
    print(f"TOTAL DE TÍTULOS QUE CUMPLEN AMBOS CRITERIOS: {total}")
    print("=" * 55)
