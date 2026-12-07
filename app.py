import pandas as pd
import requests
import streamlit as st


st.set_page_config(
    page_title="Panorama de videojuegos RAWG",
    page_icon="🎮",
    layout="wide",
)

PAL = {
    "gray": "#B9C3D1",
    "blue": "#1C4C9A",
    "yellow": "#E69F00",
    "light_blue": "#56B4E9",
    "green": "#009E73",
    "deep_blue": "#0072B2",
}


@st.cache_data(ttl=3600, show_spinner="Consultando RAWG...")
def fetch_games(token: str) -> pd.DataFrame:
    url = "https://api.rawg.io/api/games"
    frames = []

    for page in range(1, 9):
        response = requests.get(
            url,
            params={
                "key": token,
                "page": page,
                "page_size": 40,
                "ordering": "-rating",
            },
            timeout=20,
        )
        response.raise_for_status()
        payload = response.json()
        rows = payload.get("results", [])
        if not rows:
            break
        frames.extend(rows)

    if not frames:
        return pd.DataFrame()

    records = []
    for game in frames:
        genre = game.get("genres", [{}])[0].get("name") if game.get("genres") else None
        records.append(
            {
                "titulo": game.get("name"),
                "fecha": game.get("released"),
                "valoracion": game.get("rating"),
                "votos": game.get("ratings_count"),
                "metacritic": game.get("metacritic"),
                "genero": genre,
            }
        )

    data = pd.DataFrame(records)
    data["fecha"] = pd.to_datetime(data["fecha"], errors="coerce")
    for column in ["valoracion", "votos", "metacritic"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    data = data.dropna(subset=["fecha", "genero", "valoracion", "votos"])

    # One row per title and at least a useful amount of data.
    data = data.drop_duplicates(subset=["titulo"])
    return data


def clean_error(message: str) -> None:
    st.error(message)
    st.stop()


st.title("Panorama de videojuegos")
st.caption("Datos públicos obtenidos de RAWG API")

try:
    TOKEN = st.secrets["mi_token"]
except Exception:
    clean_error(
        "Falta el token RAWG. Configura `.streamlit/secrets.toml` con "
        '`mi_token = "TU_CLAVE"` o agrega el secreto en Streamlit Cloud.'
    )

if not TOKEN or TOKEN == "AQUI_VA_TU_TOKEN":
    clean_error("El token RAWG no está configurado. Agrega una clave válida.")

try:
    games = fetch_games(TOKEN)
except requests.exceptions.RequestException as exc:
    clean_error(
        f"RAWG no respondió correctamente. Verifica tu clave o tu conexión. "
        f"Detalle técnico: {exc}"
    )

if games.empty:
    clean_error("No hay datos disponibles de RAWG después de limpiar el resultado.")

if len(games) < 200:
    clean_error(
        f"Se obtuvieron {len(games)} juegos válidos; se requieren al menos 200."
    )

min_date = games["fecha"].min().date()
max_date = games["fecha"].max().date()

st.sidebar.header("Controles")
date_range = st.sidebar.date_input(
    "Rango de fechas",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)
genre_options = sorted(games["genero"].dropna().unique())
selected_genres = st.sidebar.multiselect(
    "Géneros",
    options=genre_options,
    default=genre_options,
)
minimum_rating = st.sidebar.slider(
    "Valoración mínima",
    min_value=0.0,
    max_value=5.0,
    value=0.0,
    step=0.1,
)

if len(date_range) != 2:
    clean_error("Selecciona una fecha inicial y una fecha final.")

start_date, end_date = date_range
filtered = games[
    (games["fecha"].dt.date >= start_date)
    & (games["fecha"].dt.date <= end_date)
    & (games["genero"].isin(selected_genres))
    & (games["valoracion"] >= minimum_rating)
].copy()

if filtered.empty:
    clean_error(
        "No hay juegos para los filtros elegidos. Amplía el rango, "
        "elige otros géneros o reduce la valoración mínima."
    )

col1, col2, col3 = st.columns(3)
col1.metric("Juegos visibles", f"{len(filtered):,}")
col2.metric(
    "Valoración promedio",
    f"{filtered['valoracion'].mean():.2f} / 5",
)
col3.metric(
    "Votos totales",
    f"{int(filtered['votos'].sum()):,.0f}",
)

c1, c2 = st.columns(2)

with c1:
    rating_bins = pd.cut(
        filtered["valoracion"],
        bins=[0, 1, 2, 3, 4, 5],
        include_lowest=True,
        right=True,
    )
    dominant_range = rating_bins.value_counts().idxmax()
    rating_title = f"La valoración se concentra entre {dominant_range.left:.0f} y {dominant_range.right:.0f} puntos"
    rating_distribution = rating_bins.value_counts().sort_index()
    rating_distribution.index = [
        f"{interval.left:.0f}-{interval.right:.0f}" for interval in rating_distribution.index
    ]
    rating_distribution.name = "Número de juegos"
    st.subheader(rating_title)
    st.bar_chart(rating_distribution, horizontal=False, use_container_width=True)
    st.caption("Eje X: intervalo de valoración (0–5) · Eje Y: número de juegos")

with c2:
    genre_summary = (
        filtered.groupby("genero", as_index=False)
        .agg(valoracion_media=("valoracion", "mean"), juegos=("titulo", "count"))
        .sort_values("valoracion_media", ascending=False)
        .head(12)
    )
    genre_leader = genre_summary.iloc[0]
    genre_plot = genre_summary.set_index("genero")[["valoracion_media"]]
    genre_plot.columns = ["Valoración promedio (0–5)"]
    st.subheader(
        f"{genre_leader['genero']} lidera con {genre_leader['valoracion_media']:.2f} puntos"
    )
    st.bar_chart(genre_plot, use_container_width=True, horizontal=True)
    st.caption("Eje X: valoración promedio (0–5) · Eje Y: género")

c3, c4 = st.columns(2)

with c3:
    correlation = filtered[["votos", "valoracion"]].corr().iloc[0, 1]
    if correlation > 0.15:
        relation_text = "Los votos y la valoración tienden a subir juntos"
    elif correlation < -0.15:
        relation_text = "Los votos altos se asocian con valoraciones menores"
    else:
        relation_text = "No hay una relación clara entre votos y valoración"
    scatter_plot = filtered.rename(
        columns={
            "votos": "Número de votos",
            "valoracion": "Valoración (0-5)",
        }
    )
    st.subheader(relation_text)
    st.scatter_chart(
        scatter_plot,
        x="Número de votos",
        y="Valoración (0-5)",
        use_container_width=True,
    )
    st.caption("Eje X: número de votos · Eje Y: valoración (0–5)")

with c4:
    trend = (
        filtered.assign(mes=filtered["fecha"].dt.to_period("M").astype(str))
        .groupby("mes", as_index=False)
        .agg(valoracion_media=("valoracion", "mean"), juegos=("titulo", "count"))
    )
    trend["mes"] = pd.to_datetime(trend["mes"])
    trend = trend.sort_values("mes")
    if len(trend) >= 2:
        change = trend.iloc[-1]["valoracion_media"] - trend.iloc[0]["valoracion_media"]
        trend_text = "subió" if change > 0.05 else "bajó" if change < -0.05 else "se mantuvo estable"
    else:
        trend_text = "no permite comparar varios meses"
    trend_plot = trend.set_index("mes")[["valoracion_media"]]
    trend_plot.columns = ["Valoración promedio (0-5)"]
    st.subheader(
        f"La valoración promedio {trend_text} del primer al último mes observado"
    )
    st.line_chart(trend_plot, use_container_width=True)
    st.caption("Eje X: mes de lanzamiento · Eje Y: valoración promedio (0–5)")
