# Fase 5 – Evaluación Final POA · Fundamentos de Programación (213022)

**Universidad Nacional Abierta y a Distancia – UNAD**
**Estudiante:** Natalia Rojas Bayona · **Grupo:** 213022A_2204

## Problema 4 – Videoteca digital
Una videoteca almacena su catálogo en una matriz con el formato
`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`.
El programa cuenta cuántos títulos cumplen **simultáneamente**:

- Calificación ≥ 8
- Año de lanzamiento ≥ 2010

## Cómo ejecutarlo
```bash
python videoteca_fase5.py
```

## Estructuras usadas
- Matriz (lista de listas) con 7 títulos
- Ciclo `for` para recorrer la matriz
- Condicional `if` con el operador lógico `and`
- Función `contar_titulos_populares(matriz, umbral, anio_limite)`

## Resultado
4 títulos cumplen ambos criterios: Interestelar, Inception, Parásitos y Dune.
