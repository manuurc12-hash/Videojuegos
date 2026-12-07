import altair as alt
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
    rating_hist = (
        alt.Chart(filtered)
        .mark_bar(color=PAL["blue"])
        .encode(
            x=alt.X("valoracion:Q", bin=alt.Bin(maxbins=20), title="Valoración (0–5)"),
            y=alt.Y("count():Q", title="Número de juegos"),
            tooltip=[alt.Tooltip("count():Q", title="Juegos")],
        )
    )
    st.altair_chart(rating_hist.properties(title=rating_title), use_container_width=True)

with c2:
    genre_summary = (
        filtered.groupby("genero", as_index=False)
        .agg(valoracion_media=("valoracion", "mean"), juegos=("titulo", "count"))
        .sort_values("valoracion_media", ascending=False)
        .head(12)
    )
    genre_chart = (
        alt.Chart(genre_summary)
        .mark_bar(color=PAL["blue"])
        .encode(
            x=alt.X("valoracion_media:Q", title="Valoración promedio (0–5)", scale=alt.Scale(domain=[0, 5])),
            y=alt.Y("genero:N", sort="-x", title="Género"),
            tooltip=[
                alt.Tooltip("genero:N", title="Género"),
                alt.Tooltip("valoracion_media:Q", format=".2f", title="Valoración"),
                alt.Tooltip("juegos:Q", title="Juegos"),
            ],
        )
    )
    genre_leader = genre_summary.iloc[0]
    st.altair_chart(
        genre_chart.properties(
            title=f"{genre_leader['genero']} lidera con {genre_leader['valoracion_media']:.2f} puntos"
        ),
        use_container_width=True,
    )

c3, c4 = st.columns(2)

with c3:
    correlation = filtered[["votos", "valoracion"]].corr().iloc[0, 1]
    if correlation > 0.15:
        relation_text = "Los votos y la valoración tienden a subir juntos"
    elif correlation < -0.15:
        relation_text = "Los votos altos se asocian con valoraciones menores"
    else:
        relation_text = "No hay una relación clara entre votos y valoración"
    scatter_chart = (
        alt.Chart(filtered)
        .mark_circle(size=55, opacity=0.65, color=PAL["light_blue"])
        .encode(
            x=alt.X("votos:Q", title="Número de votos"),
            y=alt.Y("valoracion:Q", title="Valoración (0–5)", scale=alt.Scale(domain=[0, 5])),
            tooltip=[
                alt.Tooltip("titulo:N", title="Juego"),
                alt.Tooltip("genero:N", title="Género"),
                alt.Tooltip("valoracion:Q", format=".2f"),
                alt.Tooltip("votos:Q", format=","),
            ],
        )
    )
    st.altair_chart(
        scatter_chart.properties(title=relation_text),
        use_container_width=True,
    )

with c4:
    trend = (
        filtered.assign(mes=filtered["fecha"].dt.to_period("M").astype(str))
        .groupby("mes", as_index=False)
        .agg(valoracion_media=("valoracion", "mean"), juegos=("titulo", "count"))
    )
    trend["mes"] = pd.to_datetime(trend["mes"])
    trend = trend.sort_values("mes")
    trend_chart = (
        alt.Chart(trend)
        .mark_line(point=True, color=PAL["green"])
        .encode(
            x=alt.X("mes:T", title="Mes de lanzamiento"),
            y=alt.Y("valoracion_media:Q", title="Valoración promedio (0–5)", scale=alt.Scale(domain=[0, 5])),
            tooltip=[
                alt.Tooltip("mes:T", format="%Y-%m", title="Mes"),
                alt.Tooltip("valoracion_media:Q", format=".2f", title="Valoración"),
                alt.Tooltip("juegos:Q", title="Juegos"),
            ],
        )
    )
    if len(trend) >= 2:
        change = trend.iloc[-1]["valoracion_media"] - trend.iloc[0]["valoracion_media"]
        trend_text = "subió" if change > 0.05 else "bajó" if change < -0.05 else "se mantuvo estable"
    else:
        trend_text = "no permite comparar varios meses"
    st.altair_chart(
        trend_chart.properties(
            title=f"La valoración promedio {trend_text} del primer al último mes observado"
        ),
        use_container_width=True,
    )
