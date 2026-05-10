import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium
from math import radians, sin, cos, sqrt, atan2

st.set_page_config(
    page_title="Retail Site Selection",
    page_icon="🏪",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    suburb_stats = pd.read_csv('models/suburb_scores.csv')
    return suburb_stats

@st.cache_data
def get_store_locations():
    woolworths = [
        {"name": "Woolworths Melbourne CBD", "lat": -37.8136, "lon": 144.9631},
        {"name": "Woolworths Richmond", "lat": -37.8183, "lon": 144.9671},
        {"name": "Woolworths Fitzroy", "lat": -37.7991, "lon": 144.9776},
        {"name": "Woolworths South Yarra", "lat": -37.8389, "lon": 144.9932},
        {"name": "Woolworths St Kilda", "lat": -37.8676, "lon": 144.9810},
        {"name": "Woolworths Prahran", "lat": -37.8496, "lon": 144.9916},
        {"name": "Woolworths Northcote", "lat": -37.7696, "lon": 145.0003},
        {"name": "Woolworths Brunswick", "lat": -37.7671, "lon": 144.9631},
        {"name": "Woolworths Footscray", "lat": -37.8001, "lon": 144.8996},
        {"name": "Woolworths Sunshine", "lat": -37.7884, "lon": 144.8321},
        {"name": "Woolworths Box Hill", "lat": -37.8197, "lon": 145.1236},
        {"name": "Woolworths Doncaster", "lat": -37.7889, "lon": 145.1261},
        {"name": "Woolworths Chadstone", "lat": -37.8879, "lon": 145.0807},
        {"name": "Woolworths Glen Waverley", "lat": -37.8788, "lon": 145.1631},
        {"name": "Woolworths Frankston", "lat": -38.1443, "lon": 145.1213},
        {"name": "Woolworths Dandenong", "lat": -37.9878, "lon": 145.2150},
        {"name": "Woolworths Ringwood", "lat": -37.8159, "lon": 145.2273},
        {"name": "Woolworths Werribee", "lat": -37.9040, "lon": 144.6610},
        {"name": "Woolworths Craigieburn", "lat": -37.6013, "lon": 144.9440},
        {"name": "Woolworths Epping", "lat": -37.6476, "lon": 145.0298},
    ]
    coles = [
        {"name": "Coles Melbourne CBD", "lat": -37.8142, "lon": 144.9655},
        {"name": "Coles Carlton", "lat": -37.7985, "lon": 144.9660},
        {"name": "Coles Hawthorn", "lat": -37.8226, "lon": 145.0298},
        {"name": "Coles Malvern", "lat": -37.8566, "lon": 145.0251},
        {"name": "Coles Brighton", "lat": -37.9049, "lon": 145.0005},
        {"name": "Coles Moonee Ponds", "lat": -37.7648, "lon": 144.9209},
        {"name": "Coles Essendon", "lat": -37.7508, "lon": 144.9197},
        {"name": "Coles Coburg", "lat": -37.7438, "lon": 144.9644},
        {"name": "Coles Preston", "lat": -37.7457, "lon": 145.0085},
        {"name": "Coles Camberwell", "lat": -37.8245, "lon": 145.0590},
        {"name": "Coles Knox", "lat": -37.8734, "lon": 145.2410},
        {"name": "Coles Fountain Gate", "lat": -38.0041, "lon": 145.2265},
        {"name": "Coles Highpoint", "lat": -37.7892, "lon": 144.8780},
        {"name": "Coles Watergardens", "lat": -37.6882, "lon": 144.7921},
        {"name": "Coles Greensborough", "lat": -37.7023, "lon": 145.1025},
    ]
    return pd.DataFrame(woolworths), pd.DataFrame(coles)

suburb_stats = load_data()
woolworths_df, coles_df = get_store_locations()

# Header
st.title("🏪 Retail Site Selection Platform")
st.markdown("**Data-driven expansion strategy for Woolworths Victoria | Melbourne Housing Data + Competitive Analysis**")
st.divider()

# KPIs
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Suburbs Analysed", f"{len(suburb_stats):,}")
with col2:
    st.metric("High Potential Sites", f"{len(suburb_stats[suburb_stats['final_score']>=40]):,}")
with col3:
    st.metric("Existing Woolworths", f"{len(woolworths_df):,}")
with col4:
    st.metric("Coles Competitors", f"{len(coles_df):,}")
with col5:
    st.metric("Avg Site Score", f"{suburb_stats['final_score'].mean():.1f}/100")

st.divider()

# Sidebar
st.sidebar.title("⚙️ Controls")
page = st.sidebar.radio("Navigate", [
    "🗺️ Interactive Map",
    "🏆 Top Locations",
    "📊 Analysis",
    "💰 Revenue Projector"
])

# Score filter
min_score = st.sidebar.slider("Minimum Score Filter", 0, 60, 0)
filtered = suburb_stats[suburb_stats['final_score'] >= min_score]
st.sidebar.markdown(f"**Showing {len(filtered)} suburbs**")

# Region filter
regions = ['All'] + sorted(suburb_stats['region'].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Filter by Region", regions)
if selected_region != 'All':
    filtered = filtered[filtered['region'] == selected_region]

# ─── PAGE 1: MAP ───
if page == "🗺️ Interactive Map":
    st.header("Site Selection Map")
    st.markdown("🟢 High Potential | 🟡 Medium Potential | 🔴 Low Potential | 🛒 Woolworths | 🛒 Coles")

    def get_color(score):
        if score >= 40: return '#2ecc71'
        elif score >= 25: return '#f39c12'
        else: return '#e74c3c'

    m = folium.Map(location=[-37.8136, 144.9631], zoom_start=9,
                   tiles='CartoDB dark_matter')

    for _, row in filtered.iterrows():
        folium.CircleMarker(
            location=[row['lat'], row['lon']],
            radius=7,
            color=get_color(row['final_score']),
            fill=True,
            fill_opacity=0.8,
            popup=folium.Popup(f"""
                <b>{row['Suburb']}</b><br>
                Final Score: {row['final_score']}/100<br>
                Income Score: {row['income_score']}<br>
                Market Size: {row['market_size_score']}<br>
                Competition: {row['competition_score']}<br>
                Cannibalization: {row['cannibalization_score']}<br>
                Median Price: ${row['median_price']:,.0f}
            """, max_width=200),
            tooltip=f"{row['Suburb']}: {row['final_score']}"
        ).add_to(m)

    for _, row in woolworths_df.iterrows():
        folium.Marker(
            location=[row['lat'], row['lon']],
            tooltip=row['name'],
            icon=folium.Icon(color='green', icon='shopping-cart', prefix='fa')
        ).add_to(m)

    for _, row in coles_df.iterrows():
        folium.Marker(
            location=[row['lat'], row['lon']],
            tooltip=row['name'],
            icon=folium.Icon(color='red', icon='shopping-cart', prefix='fa')
        ).add_to(m)

    st_folium(m, width=1200, height=600)

# ─── PAGE 2: TOP LOCATIONS ───
elif page == "🏆 Top Locations":
    st.header("Top Recommended Locations")

    n = st.slider("Show Top N suburbs", 5, 30, 10)
    top_n = suburb_stats.nlargest(n, 'final_score')

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            top_n,
            x='final_score',
            y='Suburb',
            orientation='h',
            color='final_score',
            color_continuous_scale='Greens',
            title=f'Top {n} Suburbs by Final Score',
            text='final_score'
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(yaxis={'categoryorder': 'total ascending'}, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.scatter(
            top_n,
            x='median_price',
            y='final_score',
            size='property_count',
            color='region',
            hover_name='Suburb',
            title='Price vs Score (bubble = market size)',
            labels={'median_price': 'Median Price ($)', 'final_score': 'Site Score'}
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Detailed Score Breakdown")
    display_cols = ['Suburb', 'final_score', 'income_score', 'market_size_score',
                    'competition_score', 'cannibalization_score', 'median_price', 'region']
    st.dataframe(
        top_n[display_cols].rename(columns={
            'final_score': 'Final Score',
            'income_score': 'Income',
            'market_size_score': 'Market Size',
            'competition_score': 'Competition',
            'cannibalization_score': 'Cannibalization',
            'median_price': 'Median Price ($)',
            'region': 'Region'
        }),
        use_container_width=True
    )

# ─── PAGE 3: ANALYSIS ───
elif page == "📊 Analysis":
    st.header("Market Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.histogram(
            suburb_stats,
            x='final_score',
            nbins=30,
            title='Score Distribution Across All Suburbs',
            color_discrete_sequence=['#3498db']
        )
        fig.add_vline(x=suburb_stats['final_score'].mean(),
                      line_dash="dash", line_color="red",
                      annotation_text=f"Mean: {suburb_stats['final_score'].mean():.1f}")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        region_avg = suburb_stats.groupby('region')['final_score'].mean().reset_index()
        fig2 = px.bar(
            region_avg,
            x='region',
            y='final_score',
            title='Average Score by Region',
            color='final_score',
            color_continuous_scale='RdYlGn'
        )
        fig2.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Score Component Analysis")
    st.image('models/site_analysis.png')

# ─── PAGE 4: REVENUE PROJECTOR ───
elif page == "💰 Revenue Projector":
    st.header("Revenue Projector")
    st.markdown("Estimate potential revenue for top locations based on market assumptions.")

    col1, col2 = st.columns(2)

    with col1:
        weekly_spend = st.slider("Avg Weekly Spend Per Household (AUD)", 100, 400, 200)
        market_share = st.slider("Expected Market Share (%)", 5, 40, 20)
        households_per_property = st.slider("Avg Households Per Property", 1, 4, 2)

    with col2:
        weeks_per_year = 52
        top_sites = suburb_stats.nlargest(10, 'final_score').copy()
        top_sites['est_households'] = top_sites['property_count'] * households_per_property
        top_sites['est_annual_revenue'] = (
            top_sites['est_households'] *
            weekly_spend *
            (market_share/100) *
            weeks_per_year
        )

        fig = px.bar(
            top_sites,
            x='Suburb',
            y='est_annual_revenue',
            title='Estimated Annual Revenue - Top 10 Sites',
            color='est_annual_revenue',
            color_continuous_scale='Greens',
            text=top_sites['est_annual_revenue'].apply(lambda x: f'${x/1e6:.1f}M')
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(xaxis_tickangle=-30, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    total_revenue = top_sites['est_annual_revenue'].sum()
    st.metric("Total Estimated Annual Revenue (Top 10 Sites)", f"${total_revenue/1e6:.1f}M")

    st.dataframe(
        top_sites[['Suburb', 'property_count', 'est_households', 'est_annual_revenue']].rename(
            columns={
                'property_count': 'Properties',
                'est_households': 'Est. Households',
                'est_annual_revenue': 'Est. Annual Revenue ($)'
            }
        ),
        use_container_width=True
    )

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    Built by Saif Ullah | Melbourne Housing Data + Competitive Analysis | 
    <a href='https://github.com/saif06910'>GitHub</a>
</div>
""", unsafe_allow_html=True)