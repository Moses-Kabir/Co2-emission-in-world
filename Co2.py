import pandas as pd
import plotly.express as px

# 1. Load your file (using the 'r' to avoid the path error)
file_path = r'c:\Users\user\Downloads\WB_WDI_EN_GHG_CO2_TR_MT_CE_AR5.csv'
df = pd.read_csv(file_path)

# 2. UPDATE THESE NAMES TO MATCH YOUR FILE
country_col = 'REF_AREA_LABEL'  # This contains the country names
emissions_col = 'OBS_VALUE'     # This contains the emission numbers
year_col = 'TIME_PERIOD'        # This contains the years
iso_col = 'REF_AREA'            # This contains the 3-letter country codes (USA, etc.)

# 3. Clean the data 
# (Filtering out any rows where emission values might be missing)
df = df.dropna(subset=[emissions_col])

# Get the most recent year in the data
latest_year = df[year_col].max()
df_latest = df[df[year_col] == latest_year]

# --- VISUALIZATION 1: Global Map ---
fig_map = px.choropleth(
    df_latest,
    locations=iso_col,         # World Bank files usually use 3-letter codes in REF_AREA
    color=emissions_col,
    hover_name=country_col,
    title=f"Transport Sector CO2 Emissions in {latest_year}",
    color_continuous_scale=px.colors.sequential.Reds
)
fig_map.show()

# --- VISUALIZATION 2: Top 10 Emitters ---
top_10 = df_latest.nlargest(10, emissions_col)
fig_bar = px.bar(
    top_10,
    x=country_col,
    y=emissions_col,
    text=emissions_col,
    title=f"Top 10 Emitters in Transport ({latest_year})",
    color=emissions_col,
    color_continuous_scale='Reds'
)
fig_bar.show()

# --- VISUALIZATION 3: Trend Over Time ---
# Let's pick a few countries to compare
# You can change these names to any countries present in your 'REF_AREA_LABEL' column
target_countries = ['United States', 'China', 'India', 'United Kingdom', 'Brazil']
df_trends = df[df[country_col].isin(target_countries)]

fig_trend = px.line(
    df_trends,
    x=year_col,
    y=emissions_col,
    color=country_col,
    title="Transport Carbon Emission Trends Over Time"
)
fig_trend.show()