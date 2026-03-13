import folium
import numpy                   as np
import pandas                  as pd
import streamlit               as st
import streamlit.components.v1 as components

from utils.data_process import *
from folium.plugins     import MarkerCluster
from streamlit_folium   import st_folium

### Configuring the page ###
st.set_page_config(
    page_title="Zomato Dashboard",
    page_icon="img/zomato_logo.png",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "## Zomato Dashboard\nCurated by Brian Oliveira"
    }
)

### Loading and Processing Data ###
df_raw = load_data('data/zomato.csv')

### Sidebar ###

### Sidebar Filter ###
st.sidebar.markdown('### Filters')

if 'countries' not in st.session_state:
    st.session_state['countries'] = ['Brazil', 'United States of America', 'Canada', 'Australia', 'India']

country_filter = st.sidebar.multiselect('Choose the country', df_raw['country'].unique(), default=st.session_state['countries'])

st.session_state['countries'] = country_filter

### Sidebar Logo ###
# st.sidebar.image('img/zomato_logo.png')
st.sidebar.markdown('# Zomato Company', text_alignment='center')
st.sidebar.markdown('Fastest delivery in town!', text_alignment='center')


### Sidebar Footer ###
st.sidebar.divider()
st.sidebar.caption('Curated by Brian Oliveira', text_alignment='center')

df = df_raw.loc[df_raw['country'].isin(st.session_state['countries']), :].copy()

# -----------------------------------------------------------------

### Page title ###
st.title('Zomato Restaurants - General Dashboard')
st.write("For people who want to taste the best cuisines of every part of the world.")

### Metrics ###
st.markdown('## General Metrics')

col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric('Restaurants', df['restaurant_id'].count(), format='localized')
    
with col2:
    st.metric('Countries', df['country'].nunique(), format='localized')

with col3:
    st.metric('Cities', df['city'].nunique(), format='localized')

with col4:
    st.metric('Votes', df['votes'].sum(), format='localized')
        
with col5:
    st.metric('Cuisine Types', df['cuisines'].nunique(), format='localized')

### Map ###
if st.session_state['countries']:
    # Ajuste de zoom dinâmico: se muitos países, zoom out.
    zoom_level = 3 if len(st.session_state['countries']) == 1 else 2
    
    map_center = [df['latitude'].mean(), df['longitude'].mean()]
    
    m = folium.Map(
        location=map_center,
        zoom_start=zoom_level,
        tiles='CartoDB Positron',
        max_bounds=True
    )
    
    marker_cluster = MarkerCluster().add_to(m)
    
    # Pegamos os top 1000 mais votados para o mapa (garante relevância e performance)
    df_to_map = df.sort_values('votes', ascending=False).head(1000)

    for _, row in df_to_map.iterrows():
        html = f"""
            <div style="width: 200px; font-family: sans-serif;">
                <h5 style="color: #CB202D; margin:0;">{row['restaurant_name']}</h5>
                <p style="font-size: 12px; margin-top: 5px;">
                    <b>Cuisine:</b> {row['cuisines']}<br>
                    <b>Rating:</b> {row['aggregate_rating']} / 5.0<br>
                    <b>Avg Price for two:</b> {row['average_cost_for_two']:.2f}
                </p>
            </div>
        """
        folium.Marker(
            location=[row['latitude'], row['longitude']],
            popup=folium.Popup(html, max_width=250),
            icon=folium.Icon(color=row['rating_color'], icon='utensils', prefix='fa')
        ).add_to(marker_cluster)
    
    st_folium(m, width=1300, height=600, returned_objects=[], key="home_map")

else:
    st.info('Please select at least one country to visualize the map.')