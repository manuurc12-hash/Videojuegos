# Evaluación: tablero publicado con API propia

## Portada

**Nombre del estudiante:** ______________________________

**Grupo:** __________________

**API utilizada:** RAWG API

**Para qué sirve:** Permite consultar información pública de videojuegos, como
valoración, número de votos, fecha de lanzamiento y género.

## Captura del tablero completo

> Inserta aquí una captura completa del tablero ya publicado.

![Captura del tablero](captura-tablero.png)

## Lectura de las gráficas

### 1. Distribución de valoraciones

**Pregunta:** ¿Cómo se reparten las valoraciones y qué casos extremos existen?

En el filtro completo, los 288 juegos visibles se concentran en el intervalo de
4 a 5 puntos. No se registran juegos en los intervalos inferiores de 0 a 4
puntos, por lo que no aparecen casos extremos bajos en esta selección.
El tablero muestra un conjunto altamente valorado y con poca dispersión hacia
calificaciones bajas.

### 2. Comparación por género

**Pregunta:** ¿Qué género tiene mejor valoración promedio y cómo se compara con los demás?

Arcade lidera con una valoración promedio de 4.61 puntos. Casual obtiene 4.58,
Simulation 4.579, Fighting y Card 4.57, y los demás géneros visibles también se
mantienen por encima de 4.52 puntos. Las diferencias son pequeñas: no hay un
género claramente separado del resto, pero Arcade ocupa el primer lugar.

### 3. Relación entre votos y valoración

**Pregunta:** ¿Los juegos con más votos reciben también una valoración más alta?

El tablero no muestra una relación clara entre el número de votos y la
valoración. Los puntos aparecen dispersos y no forman una tendencia consistente
hacia arriba o hacia abajo. Por ello, tener muchos votos no parece garantizar
una valoración más alta dentro de los datos observados.

### 4. Evolución mensual

**Pregunta:** ¿Cómo cambió la valoración promedio de los juegos con el tiempo?

La valoración promedio subió del primer al último mes observado: pasó de 4.57
en diciembre de 1989 a 4.76 en noviembre de 2026, con una variación positiva
de 0.19 puntos. A lo largo de la serie existen fluctuaciones mensuales, pero la
diferencia neta entre ambos extremos es ascendente.

## Dificultad principal

La parte más difícil fue proteger la clave RAWG y configurar el secreto en
Streamlit Cloud sin exponerla en el código público. También requirió limpiar los
datos para eliminar fechas o géneros faltantes, limitar los resultados a juegos
válidos y adaptar las gráficas a una versión compatible con Python 3.14.
