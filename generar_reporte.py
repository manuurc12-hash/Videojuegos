from reportlab.lib.colors import HexColor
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
    textColor=HexColor("#1C4C9A"),
)
heading = ParagraphStyle(
    "HeadingCustom",
    parent=styles["Heading2"],
    textColor=HexColor("#1C4C9A"),
)

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=letter,
    rightMargin=1.6 * cm,
    leftMargin=1.6 * cm,
    topMargin=1.3 * cm,
    bottomMargin=1.3 * cm,
)

story = [
    Paragraph("Evaluación: tablero publicado con API propia", title),
    Spacer(1, 0.5 * cm),
    Paragraph("<b>Nombre del estudiante:</b> Cesar Manuel Rangel Cardenas", styles["Normal"]),
    Paragraph("<b>Grupo:</b> IDIA221", styles["Normal"]),
    Spacer(1, 0.35 * cm),
    Paragraph("<b>API utilizada:</b> RAWG API", heading),
    Paragraph(
        "RAWG es una API pública que permite consultar datos de videojuegos, "
        "incluyendo su valoración, número de votos, fecha de lanzamiento y género.",
        styles["Normal"],
    ),
    Spacer(1, 0.25 * cm),
    Paragraph("Captura completa del tablero", heading),
    Spacer(1, 0.15 * cm),
    Image("captura-tablero-completa.png", width=17.8 * cm, height=10.0 * cm),
    Paragraph(
        "Enlace al tablero: https://tablero-api-videojuegos-dxispem3jdfpxb7n9mxq95.streamlit.app/",
        styles["Normal"],
    ),
    PageBreak(),
    Paragraph("Lectura de las gráficas", styles["Heading1"]),
]

sections = [
    (
        "1. Distribución de valoraciones",
        "¿Cómo se reparten las valoraciones y qué casos extremos existen?",
        "Al usar los filtros predeterminados aparecen 288 juegos. Casi todos tienen "
        "una valoración entre 4 y 5 puntos; no hay juegos en los intervalos inferiores "
        "de 0 a 4. Esto hace que el conjunto parezca bastante positivo y que no se "
        "aprecien casos con calificaciones bajas en la selección actual.",
        "captura-distribucion.png",
    ),
    (
        "2. Comparación por género",
        "¿Qué género tiene mejor valoración promedio y cómo se compara con los demás?",
        "Arcade es el género mejor ubicado, con una valoración promedio de 4.61 puntos. "
        "Casual sigue muy de cerca con 4.58, mientras que Simulation, Fighting y Card "
        "quedan alrededor de 4.57. Aunque Arcade aparece primero, las diferencias entre "
        "géneros son pequeñas y ninguno muestra una ventaja muy marcada.",
        "captura-genero.png",
    ),
    (
        "3. Relación entre votos y valoración",
        "¿Los juegos con más votos reciben también una valoración más alta?",
        "En la gráfica no veo una relación clara entre cuántos votos recibe un juego y "
        "su valoración. Los puntos están bastante dispersos y no siguen una dirección "
        "continua hacia arriba o hacia abajo. Por eso, que un juego tenga muchos votos "
        "no parece significar necesariamente que tenga una mejor calificación.",
        "captura-votos-valoracion.png",
    ),
    (
        "4. Evolución mensual",
        "¿Cómo cambió la valoración promedio de los juegos con el tiempo?",
        "Al comparar el primer y el último mes que aparecen en la gráfica, la valoración "
        "promedio pasó de 4.57 en diciembre de 1989 a 4.76 en noviembre de 2026. Aunque "
        "la línea sube y baja durante distintos periodos, el resultado final es más alto "
        "que el inicial con una diferencia de 0.19 puntos.",
        "captura-evolucion.png",
    ),
]

for index, (section_title, question, interpretation, capture) in enumerate(sections):
    story.append(Paragraph(section_title, heading))
    story.append(Paragraph(f"<b>Pregunta:</b> {question}", styles["Normal"]))
    story.append(Spacer(1, 0.12 * cm))
    story.append(Image(capture, width=17.4 * cm, height=7.7 * cm))
    story.append(Spacer(1, 0.12 * cm))
    story.append(Paragraph(interpretation, styles["Normal"]))
    if index != len(sections) - 1:
        story.append(PageBreak())

story.extend([
    PageBreak(),
    Paragraph("Dificultad principal", styles["Heading1"]),
    Paragraph(
        "Lo que más trabajo me llevó fue entender cómo proteger la clave de RAWG y "
        "configurar el secreto en Streamlit Cloud sin dejarlo visible en el repositorio. "
        "Después tuve que revisar la limpieza de datos y la compatibilidad de las "
        "gráficas, ya que algunos valores o bibliotecas no funcionaban de la misma forma "
        "en el entorno de publicación.",
        styles["Normal"],
    ),
])

doc.build(story)
print(OUTPUT)
