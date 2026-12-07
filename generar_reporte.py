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
    Paragraph(
        "[CAPTURA DEL TABLERO COMPLETO]",
        ParagraphStyle(
            "Placeholder",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            textColor="#7A7A7A",
            borderWidth=1,
            borderColor="#B9C3D1",
            borderPadding=70,
        ),
    ),
    PageBreak(),
    Paragraph("Lectura e interpretación de las gráficas", styles["Heading1"]),
    Paragraph("1. Distribución de valoraciones", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Cómo se reparten los valores y existen casos extremos?", styles["Normal"]),
    Paragraph(
        "Escribe aquí dos o tres renglones con los resultados reales observados.",
        styles["Italic"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("2. Comparación por género", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Qué género tiene mejor valoración promedio?", styles["Normal"]),
    Paragraph(
        "Indica qué género lidera, qué diferencias se observan y qué interpretación "
        "puede hacerse con los datos visibles.",
        styles["Italic"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("3. Relación entre votos y valoración", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Estas dos variables se mueven juntas?", styles["Normal"]),
    Paragraph(
        "Describe la dirección de la relación, su intensidad visual y posibles casos "
        "atípicos.",
        styles["Italic"],
    ),
    Spacer(1, 0.35 * cm),
    Paragraph("4. Evolución mensual", styles["Heading2"]),
    Paragraph("<b>Pregunta:</b> ¿Cómo cambió la valoración con el tiempo?", styles["Normal"]),
    Paragraph(
        "Comenta los cambios observados entre los primeros y últimos meses, así como "
        "picos o descensos relevantes.",
        styles["Italic"],
    ),
    PageBreak(),
    Paragraph("Dificultad principal", styles["Heading1"]),
    Paragraph(
        "Cierra con un párrafo sobre qué fue lo más difícil: obtención y protección "
        "del token, limpieza de los datos, configuración de los controles, publicación "
        "o interpretación de las gráficas.",
        styles["Normal"],
    ),
]

doc.build(story)
print(OUTPUT)
