from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer


OUTPUT = "reporte.pdf"

styles = getSampleStyleSheet()
title = ParagraphStyle(
    "TitleCustom",
    parent=styles["Title"],
    alignment=TA_CENTER,
    textColor="#1C4C9A",
)

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=letter,
    rightMargin=1.8 * cm,
    leftMargin=1.8 * cm,
    topMargin=1.5 * cm,
    bottomMargin=1.5 * cm,
)

story = [
    Paragraph("Evaluación: tablero publicado con API propia", title),
    Spacer(1, 0.4 * cm),
    Paragraph(
        "<b>App publicada:</b> https://tablero-api-videojuegos-dxispem3jdfpxb7n9mxq95.streamlit.app/",
        styles["Normal"],
    ),
    Paragraph(
        "<b>Repositorio público:</b> https://github.com/manuurc12-hash/tablero-api-videojuegos",
        styles["Normal"],
    ),
    Spacer(1, 0.3 * cm),
    Paragraph("<b>Nombre del estudiante:</b> ______________________________", styles["Normal"]),
    Paragraph("<b>Grupo:</b> __________________", styles["Normal"]),
    Spacer(1, 0.3 * cm),
    Paragraph("<b>API utilizada:</b> RAWG API", styles["Heading2"]),
    Paragraph(
        "RAWG proporciona información pública sobre videojuegos, incluyendo "
        "valoración, número de votos, fecha de lanzamiento y género.",
        styles["Normal"],
    ),
    Spacer(1, 0.5 * cm),
    Paragraph("Captura del tablero completo", styles["Heading2"]),
    Paragraph(
        "Inserta aquí la captura tomada desde la dirección publicada.",
        styles["Normal"],
    ),
    Spacer(1, 0.3 * cm),
    Image("captura-tablero.png", width=16 * cm, height=9 * cm),
    PageBreak(),
    Paragraph("Lectura e interpretación de las gráficas", styles["Heading1"]),
    Paragraph("1. Distribución de valoraciones", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Cómo se reparten los valores y existen casos extremos?", styles["Normal"]),
    Paragraph(
        "Los 288 juegos visibles se concentran en el intervalo de 4 a 5 puntos. "
        "No aparecen juegos en los intervalos inferiores de 0 a 4, por lo que "
        "no se observan casos extremos bajos en esta selección.",
        styles["Normal"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("2. Comparación por género", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Qué género tiene mejor valoración promedio?", styles["Normal"]),
    Paragraph(
        "Arcade lidera con 4.61 puntos, seguido por Casual con 4.58 y Simulation "
        "con 4.579. Las diferencias son pequeñas y los géneros visibles mantienen "
        "valoraciones superiores a 4.52.",
        styles["Normal"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("3. Relación entre votos y valoración", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Estas dos variables se mueven juntas?", styles["Normal"]),
    Paragraph(
        "No hay una relación clara entre votos y valoración: los puntos aparecen "
        "dispersos y no forman una tendencia consistente. Tener muchos votos no "
        "parece garantizar una valoración más alta.",
        styles["Normal"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("4. Evolución mensual", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Cómo cambió la valoración con el tiempo?", styles["Normal"]),
    Paragraph(
        "La valoración promedio subió de 4.57 en diciembre de 1989 a 4.76 en "
        "noviembre de 2026, una variación positiva de 0.19 puntos. La serie presenta "
        "fluctuaciones mensuales, pero el cambio neto entre los extremos es ascendente.",
        styles["Normal"],
    ),
    PageBreak(),
    Paragraph("Dificultad principal", styles["Heading1"]),
    Paragraph(
        "La parte más difícil fue proteger la clave RAWG y configurar el secreto "
        "en Streamlit Cloud sin exponerla en el código público. También fue necesario "
        "limpiar los datos y adaptar las gráficas a una versión compatible con Python 3.14.",
        styles["Normal"],
    ),
]

doc.build(story)
print(OUTPUT)
