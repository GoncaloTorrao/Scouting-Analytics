import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# === GENERAL SETTINGS === #
st.set_page_config(page_title="Dashboard - Carlos Forbs", layout="wide")

# === LOAD DATA === #
df = pd.read_csv(
    '../../../data/Strikers-Wingers/CarlosForbs/CarlosForbsSeasonStats.csv',
    sep=';',
    skiprows=1,
    engine='python'
)

# Remove espaços e substitui '/' por '_' nos nomes das colunas
df.columns = df.columns.str.strip().str.replace('/', '_')

# === PLAYER PROFILE === #
player_profile = {
    "Name": "Carlos Roberto Forbs Borges",
    "Age": 21,
    "Club": "Club Brugge (Jupiler Pro League)",
    "Position": "Right Winger / Forward",
    "Nationality": "Portugal",
    "Height": "1.69 m",
    "Dominant Foot": "Left",
    "Market Value": "10,00 M €"
}

# === CALCULATE PER 90 METRICS === #
df['Goals_90'] = df['Gls'] / df['Min'] * 90
df['Assists_90'] = df['Ast'] / df['Min'] * 90
df['xG_90'] = df['xG'] / df['Min'] * 90
df['xAG_90'] = df['xAG'] / df['Min'] * 90
df['PrgC_90'] = df['PrgC'] / df['Min'] * 90
df['PrgP_90'] = df['PrgP'] / df['Min'] * 90
df['PrgR_90'] = df['PrgR_90'] if 'PrgR_90' in df else 0

# === SIDEBAR / TABLE OF CONTENTS === #
st.sidebar.title("📑 Table of Contents")
section = st.sidebar.radio("Jump to Section", [
    "Player Profile & Highlights",
    "Key Stats",
    "Offensive Profile",
    "Efficiency vs Expected",
    "Radar Chart",
    "Summary"
])

# === SECTIONS === #
if section == "Player Profile & Highlights":
    col1, col2 = st.columns([1.5, 2.5])
    with col1:
        st.subheader("🧍 Player Profile")
        st.image("../../../figures/Strikers-Wingers/CarlosForbs/CarlosForbsXbarcelona.webp", width=250)
        for k, v in player_profile.items():
            st.write(f"**{k}:** {v}")
    with col2:
        st.subheader("🎥 Highlights 2023/2024 (19y)")
        st.video("https://www.youtube.com/watch?v=y2LSJ4NjLBw")

elif section == "Key Stats":
    st.header("⚡ Key Performance Indicators (Per 90 Minutes)")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Goals/90", round(df['Goals_90'].iloc[0],2))
    col2.metric("Assists/90", round(df['Assists_90'].iloc[0],2))
    col3.metric("xG/90", round(df['xG_90'].iloc[0],2))
    col4.metric("xA/90", round(df['xAG_90'].iloc[0],2))

elif section == "Offensive Profile":
    st.subheader("🕸️ Offensive Profile (Per 90 Minutes)")
    metrics = ['Goals/90', 'Assists/90', 'Progressive Carries/90', 'Progressive Passes/90']
    values = [
        df['Goals_90'].iloc[0],
        df['Assists_90'].iloc[0],
        df['PrgC_90'].iloc[0],
        df['PrgP_90'].iloc[0]
    ]
    radar_df = pd.DataFrame({
        'Metric': metrics,
        'Value': values
    })
    fig_bar = px.bar(
        radar_df,
        x='Value',
        y='Metric',
        orientation='h',
        text='Value',
        title="Attacking Contribution (Per 90 Minutes)",
        color='Value',
        color_continuous_scale='Viridis'
    )
    fig_bar.update_layout(yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig_bar, use_container_width=True)

elif section == "Efficiency vs Expected":
    st.subheader("⚡ Efficiency & Contribution Metrics")

    # Calcula métricas adicionais
    mins_played = df['Min'].iloc[0]
    goals = df['Gls'].iloc[0]
    assists = df['Ast'].iloc[0]
    xG = df['xG'].iloc[0]
    xAG = df['xAG'].iloc[0]

    mins_per_goal = mins_played / goals if goals > 0 else 0
    mins_per_assist = mins_played / assists if assists > 0 else 0
    xG_eff = goals / xG * 100 if xG > 0 else 0
    xAG_eff = assists / xAG * 100 if xAG > 0 else 0
    total_contrib = goals + assists
    mins_per_contrib = mins_played / total_contrib if total_contrib > 0 else 0

    # Cria DataFrame para visualização
    efficiency_df = pd.DataFrame({
        "Metric": [
            "Goals", "Assists",
            "Minutes per Goal", "Minutes per Assist", "Goals vs xG (%)", "Assists vs xAG (%)", 
            "Total Goal Contributions", "Minutes per Contribution"
        ],
        "Value": [
            goals, assists,
            round(mins_per_goal,1), round(mins_per_assist,1),
            f"{xG_eff:.1f}%", f"{xAG_eff:.1f}%",
            total_contrib, round(mins_per_contrib,1)
        ]
    })

    # Tabela interativa
    st.table(efficiency_df)


elif section == "Radar Chart":
    st.subheader("🕸️ Offensive Profile Radar (Per 90)")

    # Define métricas e valores incluindo Progressive Runs
    metrics = ['Goals/90', 'Assists/90', 'Progressive Carries/90', 'Progressive Passes/90', 'Progressive Passes Received/90']
    values = [
        df['Goals_90'].iloc[0],
        df['Assists_90'].iloc[0],
        df['PrgC_90'].iloc[0],
        df['PrgP_90'].iloc[0],
        df['PrgR_90'].iloc[0]  
    ]

    radar = go.Figure()
    radar.add_trace(go.Scatterpolar(
        r=values,
        theta=metrics,
        fill='toself',
        name='Carlos Forbs'
    ))
    radar.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        showlegend=False,
        title="Offensive Profile Radar (Per 90)"
    )
    st.plotly_chart(radar, use_container_width=True)


elif section == "Summary":
    st.markdown("---")
    st.markdown(
        f"""
        ### 📝 Summary
        **{player_profile['Name']}**, aged **{player_profile['Age']}**, currently playing for **{player_profile['Club']}**, has averaged **{round(df['xG_90'].iloc[0], 2)} xG** and **{round(df['xAG_90'].iloc[0], 2)} xA** per 90 minutes this season.  
        He also completes around **{round(df['PrgC_90'].iloc[0], 1)} progressive carries/90**, **{round(df['PrgP_90'].iloc[0], 1)} progressive passes/90**, showing his contribution in attack and build-up play.
        """
    )
