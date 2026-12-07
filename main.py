import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI ECO KG",
    page_icon="🌱",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #101a16;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background: #172820;
}
.metric-card {
    background: #1b3026;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #31533e;
}
.metric-title {
    color: #a5b5aa;
    font-size: 14px;
}
.metric-value {
    color: #ffffff;
    font-size: 30px;
    font-weight: bold;
}
.metric-status {
    color: #66d69a;
    font-size: 13px;
}
h1, h2, h3 {
    color: #e8f5eb !important;
}
</style>
""", unsafe_allow_html=True)

# Боковое меню
st.sidebar.title("🌱 AI ECO KG")
st.sidebar.caption("Экологическая система Кыргызстана")
st.sidebar.divider()

page = st.sidebar.radio(
    "НАВИГАЦИЯ",
    [
        "Главная",
        "Мониторинг воздуха",
        "AI-прогноз",
        "Аналитика",
        "AI-помощник"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Кыргызстан | Экология и ИИ")

# Главная
if page == "Главная":

    st.title("🌍 Панель управления")
    st.caption("Интеллектуальная система мониторинга качества воздуха")

    st.info("Демонстрационный режим: показатели ниже являются тестовыми данными.")

    st.subheader("Общая статистика")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("AQI", "145", "Умеренно загрязнён"),
        ("PM2.5", "65 мкг/м³", "Повышенный уровень"),
        ("PM10", "82 мкг/м³", "Тестовый показатель"),
        ("Городов", "5", "В системе мониторинга")
    ]

    for col, item in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">{item[0]}</div>
                <div class="metric-value">{item[1]}</div>
                <div class="metric-status">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    left, right = st.columns(2)

    # График загрязнения
    with left:
        st.subheader("📊 Загрязнение воздуха")

        df = pd.DataFrame({
            "День": ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
            "PM2.5": [35, 48, 42, 65, 58, 72, 65],
            "PM10": [45, 55, 52, 70, 68, 85, 82]
        })

        fig = px.line(
            df,
            x="День",
            y=["PM2.5", "PM10"],
            markers=True,
            title="Динамика загрязнения"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#1b3026",
            plot_bgcolor="#1b3026",
            legend_title="Показатели"
        )

        st.plotly_chart(fig, use_container_width=True)

    # Города
    with right:
        st.subheader("🏙️ Качество воздуха по городам")

        cities = pd.DataFrame({
            "Город": ["Бишкек", "Ош", "Каракол", "Токмок", "Нарын"],
            "AQI": [145, 85, 42, 110, 35]
        })

        fig2 = px.bar(
            cities,
            x="Город",
            y="AQI",
            color="AQI",
            title="Индекс качества воздуха",
            color_continuous_scale=["#39b86b", "#e5bd40", "#e65c4f"]
        )

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="#1b3026",
            plot_bgcolor="#1b3026"
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("🤖 Анализ экологической ситуации")

    st.markdown("""
    <div class="metric-card">
        <h3>AI ECO — экологический анализ</h3>
        <p>Система демонстрирует повышенный уровень загрязнения
        в Бишкеке по тестовым показателям.</p>
        <p>Рекомендуется следить за качеством воздуха
        и ограничивать интенсивную физическую активность
        на улице при высоком загрязнении.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📍 Мониторинг городов")
    st.dataframe(cities, use_container_width=True, hide_index=True)

# Остальные разделы
elif page == "Мониторинг воздуха":
    st.title("🌫️ Мониторинг воздуха")
    st.write("Здесь будет подробный анализ PM2.5, PM10 и AQI.")

elif page == "AI-прогноз":
    st.title("🤖 Прогноз загрязнения")
    st.write("Здесь подключим нашу модель машинного обучения.")

elif page == "Аналитика":
    st.title("📈 Экологическая аналитика")
    st.write("Здесь появятся исторические данные и статистика.")

elif page == "AI-помощник":
    st.title("💬 AI-помощник")
    st.write("Здесь создадим интеллектуального экологического помощника.")
