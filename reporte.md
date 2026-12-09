# Evaluación: tablero publicado con API propia

## Portada

**Nombre del estudiante:** Cesar Manuel Rangel Cardenas

**Grupo:** IDIA221

**API utilizada:** RAWG API

**Para qué sirve:** Permite consultar información pública de videojuegos, como
valoración, número de votos, fecha de lanzamiento y género.

## Captura del tablero completo

![Captura completa del tablero](captura-tablero-completa.png)

## Lectura de las gráficas

### 1. Distribución de valoraciones

**Pregunta:** ¿Cómo se reparten las valoraciones y qué casos extremos existen?

Al usar los filtros predeterminados aparecen 288 juegos. Casi todos tienen una
valoración entre 4 y 5 puntos; no hay juegos en los intervalos inferiores de
0 a 4. Esto hace que el conjunto parezca bastante positivo y que no se aprecien
casos con calificaciones bajas en la selección actual.

![Distribución de valoraciones](captura-distribucion.png)

### 2. Comparación por género

**Pregunta:** ¿Qué género tiene mejor valoración promedio y cómo se compara con los demás?

Arcade es el género mejor ubicado, con una valoración promedio de 4.61 puntos.
Casual sigue muy de cerca con 4.58, mientras que Simulation, Fighting y Card
quedan alrededor de 4.57. Aunque Arcade aparece primero, las diferencias entre
géneros son pequeñas y ninguno muestra una ventaja muy marcada.

![Comparación por género](captura-genero.png)

### 3. Relación entre votos y valoración

**Pregunta:** ¿Los juegos con más votos reciben también una valoración más alta?

En la gráfica no veo una relación clara entre cuántos votos recibe un juego y
su valoración. Los puntos están bastante dispersos y no siguen una dirección
continua hacia arriba o hacia abajo. Por eso, que un juego tenga muchos votos
no parece significar necesariamente que tenga una mejor calificación.

![Relación entre votos y valoración](captura-votos-valoracion.png)

### 4. Evolución mensual

**Pregunta:** ¿Cómo cambió la valoración promedio de los juegos con el tiempo?

Al comparar el primer y el último mes que aparecen en la gráfica, la valoración
promedio pasó de 4.57 en diciembre de 1989 a 4.76 en noviembre de 2026. Aunque
la línea sube y baja durante distintos periodos, el resultado final es más alto
que el inicial con una diferencia de 0.19 puntos.

![Evolución mensual](captura-evolucion.png)

## Dificultad principal

Lo que más trabajo me llevó fue entender cómo proteger la clave de RAWG y
configurar el secreto en Streamlit Cloud sin dejarlo visible en el repositorio.
Después tuve que revisar la limpieza de datos y la compatibilidad de las
gráficas, ya que algunos valores o bibliotecas no funcionaban de la misma forma
en el entorno de publicación.
