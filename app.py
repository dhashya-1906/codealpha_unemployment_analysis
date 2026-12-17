import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ============== PAGE CONFIG ==============

st.set_page_config(
    page_title="The India Employment Report",
    page_icon="📑",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============== DESIGN ==============

st.markdown("""
<style>
.stApp {
    background: #F5F1E8;
    color: #252B35;
}

.block-container {
    max-width: 1250px;
    padding-top: 3rem;
    padding-bottom: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3 {
    color: #252B35 !important;
    font-family: Georgia, serif;
}

p {
    color: #454545;
}

[data-testid="stSidebar"] {
    background: #252B35;
}

[data-testid="stSidebar"] * {
    color: #F5F1E8;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 5px;
    border-bottom: 4px solid #D97745;
}

[data-testid="stMetricValue"] {
    color: #D97745;
}

.hero {
    background: #252B35;
    padding: 45px;
    border-radius: 5px;
    margin-top: 10px;
    margin-bottom: 30px;
}

.hero h1 {
    color: #F5F1E8 !important;
    font-size: clamp(32px, 5vw, 55px);
}

.hero p {
    color: #E7DCCB;
    font-size: 17px;
}

.eyebrow {
    color: #D97745 !important;
    font-weight: bold;
    letter-spacing: 3px;
}

.story {
    background: #EAE3D6;
    padding: 22px;
    border-left: 4px solid #D97745;
    margin-bottom: 15px;
}

.big-number {
    font-family: Georgia, serif;
    font-size: 36px;
    color: #D97745;
    font-weight: bold;
}

hr {
    border-color: #D5CCBD;
}

.stButton button {
    background: #D97745;
    color: white;
    border-radius: 4px;
}

@media (max-width: 768px) {
    .block-container {
        padding-top: 2rem;
    }

    .hero {
        padding: 25px;
    }
}
</style>
""", unsafe_allow_html=True)


# ============== LOAD ORIGINAL DATA ==============

base_dir = Path(__file__).parent

dataset_path = base_dir / "Unemployment in India.csv"

if not dataset_path.exists():
    dataset_path = base_dir / "Unemployment_Rate_upto_11_2020.csv"

if not dataset_path.exists():
    st.error("CodeAlpha dataset not found. Please check your project folder.")
    st.stop()

df = pd.read_csv(dataset_path)

df.columns = df.columns.str.strip()

# Clean column names and values
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

rate_col = next(
    (c for c in df.columns if "unemployment rate" in c.lower()),
    None
)

region_col = next(
    (c for c in df.columns if c.lower() == "region"),
    None
)

date_col = next(
    (c for c in df.columns if c.lower() == "date"),
    None
)

area_col = next(
    (c for c in df.columns if c.lower() == "area"),
    None
)

employed_col = next(
    (c for c in df.columns if "estimated employed" in c.lower()),
    None
)

participation_col = next(
    (c for c in df.columns if "labour participation" in c.lower()),
    None
)

if rate_col is None:
    st.error("Unemployment rate column not found.")
    st.write("Available columns:", df.columns.tolist())
    st.stop()

df[rate_col] = pd.to_numeric(
    df[rate_col].astype(str).str.replace(",", ""),
    errors="coerce"
)

if employed_col:
    df[employed_col] = pd.to_numeric(
        df[employed_col].astype(str).str.replace(",", ""),
        errors="coerce"
    )

if participation_col:
    df[participation_col] = pd.to_numeric(
        df[participation_col].astype(str).str.replace(",", ""),
        errors="coerce"
    )

if date_col:
    df[date_col] = pd.to_datetime(
        df[date_col],
        errors="coerce",
        dayfirst=True
    )

df = df.dropna(subset=[rate_col])

if df.empty:
    st.error("No valid unemployment records found.")
    st.stop()


# ============== CHART STYLE ==============

def style_chart(fig):
    fig.update_layout(
        paper_bgcolor="#F5F1E8",
        plot_bgcolor="#F5F1E8",
        font_color="#252B35",
        title_font_family="Georgia",
        margin=dict(l=15, r=15, t=60, b=20)
    )
    return fig


# ============== SIDEBAR ==============

st.sidebar.markdown("## THE EMPLOYMENT REPORT")
st.sidebar.caption("INDIA | DATA & RESEARCH")
st.sidebar.divider()

page = st.sidebar.radio(
    "EXPLORE",
    [
        "The Brief",
        "The Trends",
        "Regional Stories",
        "Employment Analysis",
        "The Data Desk"
    ]
)

st.sidebar.divider()
st.sidebar.caption("CODEALPHA INTERNSHIP")
st.sidebar.caption("TASK 2 | UNEMPLOYMENT ANALYSIS")


# ============== HOME / BRIEF ==============

if page == "The Brief":

    st.markdown("""
    <div class="hero">
        <p class="eyebrow">SPECIAL DATA REPORT | INDIA</p>
        <h1>The State of Employment</h1>
        <p>Understanding unemployment, workforce patterns
        and India's changing employment landscape.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### THE NUMBERS THAT MATTER")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Unemployment",
        f"{df[rate_col].mean():.2f}%"
    )

    c2.metric(
        "Highest Recorded Rate",
        f"{df[rate_col].max():.2f}%"
    )

    c3.metric(
        "Total Records",
        f"{len(df):,}"
    )

    st.divider()

    left, right = st.columns([1.6, 1])

    with left:

        st.subheader("The Bigger Picture")

        if date_col and df[date_col].notna().any():

            trend = (
                df.dropna(subset=[date_col])
                .groupby(date_col)[rate_col]
                .mean()
                .reset_index()
                .sort_values(date_col)
            )

            fig = px.area(
                trend,
                x=date_col,
                y=rate_col,
                title="Unemployment Over Time",
                color_discrete_sequence=["#D97745"]
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        else:
            st.info("Date information unavailable.")

    with right:

        st.subheader("Research Snapshot")

        st.markdown(f"""
        <div class="story">
            <div class="big-number">{len(df):,}</div>
            <b>Records Analysed</b>
            <p>Observations in the original dataset.</p>
        </div>
        """, unsafe_allow_html=True)

        if region_col:

            st.markdown(f"""
            <div class="story">
                <div class="big-number">
                    {df[region_col].nunique()}
                </div>
                <b>Regions Covered</b>
                <p>Unique regions in the dataset.</p>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    st.subheader("What Does the Data Tell Us?")

    st.write(
        f"The average unemployment rate is "
        f"{df[rate_col].mean():.2f}%. "
        f"The recorded values range from "
        f"{df[rate_col].min():.2f}% to "
        f"{df[rate_col].max():.2f}%."
    )


# ============== TRENDS ==============

elif page == "The Trends":

    st.markdown(
        '<p class="eyebrow">DATA INVESTIGATION / 01</p>',
        unsafe_allow_html=True
    )

    st.title("The Unemployment Timeline")

    st.write("Explore unemployment patterns across recorded periods.")

    if date_col and df[date_col].notna().any():

        trend = (
            df.dropna(subset=[date_col])
            .groupby(date_col)[rate_col]
            .mean()
            .reset_index()
            .sort_values(date_col)
        )

        fig = px.line(
            trend,
            x=date_col,
            y=rate_col,
            markers=True,
            title="Unemployment Rate Over Time",
            color_discrete_sequence=["#D97745"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        fig2 = px.bar(
            trend,
            x=date_col,
            y=rate_col,
            title="Period-wise Comparison",
            color_discrete_sequence=["#263B59"]
        )

        st.plotly_chart(
            style_chart(fig2),
            use_container_width=True
        )

    else:
        st.warning("No usable date information available.")


# ============== REGIONAL ANALYSIS ==============

elif page == "Regional Stories":

    st.markdown(
        '<p class="eyebrow">DATA INVESTIGATION / 02</p>',
        unsafe_allow_html=True
    )

    st.title("A Regional Perspective")

    if region_col:

        regional = (
            df.groupby(region_col)[rate_col]
            .mean()
            .reset_index()
            .sort_values(rate_col, ascending=False)
        )

        fig = px.bar(
            regional,
            x=rate_col,
            y=region_col,
            orientation="h",
            title="Average Unemployment by Region",
            color=rate_col,
            color_continuous_scale=["#EAC7A9", "#D97745"]
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

        st.subheader("Regional Statistics")

        st.dataframe(
            regional,
            use_container_width=True
        )

    else:
        st.warning("Region column is not available.")


# ============== EMPLOYMENT ANALYSIS ==============

elif page == "Employment Analysis":

    st.markdown(
        '<p class="eyebrow">DATA INVESTIGATION / 03</p>',
        unsafe_allow_html=True
    )

    st.title("Employment Analysis")

    if employed_col:

        st.subheader("Estimated Employment Distribution")

        fig = px.histogram(
            df,
            x=employed_col,
            nbins=30,
            title="Distribution of Estimated Employment",
            color_discrete_sequence=["#263B59"]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    else:
        st.info("Estimated employment column unavailable.")

    if participation_col:

        st.subheader("Labour Participation")

        fig2 = px.histogram(
            df,
            x=participation_col,
            nbins=25,
            title="Labour Participation Distribution",
            color_discrete_sequence=["#D97745"]
        )

        st.plotly_chart(
            style_chart(fig2),
            use_container_width=True
        )

    else:
        st.info("Labour participation column unavailable.")

    if area_col:

        st.subheader("Urban and Rural Comparison")

        area_data = (
            df.groupby(area_col)[rate_col]
            .mean()
            .reset_index()
        )

        fig3 = px.pie(
            area_data,
            names=area_col,
            values=rate_col,
            title="Average Unemployment by Area",
            color_discrete_sequence=["#D97745", "#263B59"]
        )

        st.plotly_chart(
            style_chart(fig3),
            use_container_width=True
        )


# ============== DATA DESK ==============

elif page == "The Data Desk":

    st.markdown(
        '<p class="eyebrow">OPEN DATA / 04</p>',
        unsafe_allow_html=True
    )

    st.title("Explore the Dataset")

    st.write("Search, inspect and download the original data.")

    search = st.text_input("Search dataset records")

    display_df = df.copy()

    if search:

        mask = display_df.astype(str).apply(
            lambda col: col.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        display_df = display_df[mask]

    st.caption(f"Showing {len(display_df)} records")

    st.dataframe(
        display_df,
        use_container_width=True,
        height=420
    )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Dataset CSV",
        data=csv,
        file_name="employment_analysis.csv",
        mime="text/csv"
    )


# ============== FOOTER ==============

st.divider()

st.markdown("""
<center>
<b>THE INDIA EMPLOYMENT REPORT</b>
<br>
Data-driven research | CodeAlpha Internship | Task 2
</center>
""", unsafe_allow_html=True)