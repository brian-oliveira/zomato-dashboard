import numpy                   as np
import pandas                  as pd
import streamlit               as st

import plotly.express          as px
import plotly.graph_objects    as go

from utils.data_process        import *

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

# ---------------------------------------------------------------------------------------------------- #

### Main page ###

### Page title ###
st.title('Zomato Restaurants - City Dashboard')
st.write("For people who want to taste the best cuisines of every part of the world.")

# Top 10 - Cities with most Restaurants
aux1 = df.loc[:, ['restaurant_id','city','country']].groupby(['city','country']).count().sort_values(by='restaurant_id',ascending=False).reset_index().rename(columns={'city':'City','restaurant_id':'Number of Restaurants','country':'Country'}).head(10)
fig = px.bar(aux1, y='Number of Restaurants', x='City', text_auto='.2s',title='Top 10 - Cities with most Restaurants', color='Country', color_discrete_map=country_color)
st.plotly_chart(fig, use_container_width=True)

st.divider()

col1, col2 = st.columns(2)

with col1:
    # Top 7 - Restaurants above Average Rating of 4.0
    df_aux1 = df.loc[df['aggregate_rating'] > 4]
    aux2 = df_aux1.loc[:, ['restaurant_id', 'city', 'country']].groupby(['city', 'country']).count().sort_values(by='restaurant_id',ascending=False).reset_index().rename(columns={'city':'City','restaurant_id':'Number of Restaurants','country':'Country'}).head(7)
    fig1 = px.bar(aux2, y='Number of Restaurants', x='City', text_auto='.2s', title='Top 7 - Restaurants above Average Rating of 4.0', color='Country', color_discrete_map=country_color)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    # Top 7 - Restaurants below Average Rating of 2.5
    df_aux2 = df.loc[df['aggregate_rating'] < 2.5]
    aux3 = df_aux2.loc[:, ['restaurant_id', 'city', 'country']].groupby(['city', 'country']).count().sort_values(by='restaurant_id',ascending=False).reset_index().rename(columns={'city':'City','restaurant_id':'Number of Restaurants','country':'Country'}).head(7)
    fig2 = px.bar(aux3, y='Number of Restaurants', x='City', text_auto='.2s', title='Top 7 - Restaurants below Average Rating of 2.5', color='Country', color_discrete_map=country_color)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Top 10 - Cities with Cuisine Diversity
aux4 = df.loc[:,['city','country','cuisines']].groupby(['city','country'])['cuisines'].nunique().sort_values(ascending=False).reset_index().rename(columns={'city':'City','cuisines':'Number of Cuisines','country':'Country'}).head(10)
fig3 = px.bar(aux4, y='Number of Cuisines', x='City', text_auto='.2s', title='Top 10 - Cities with Cuisine Diversity', color='Country', color_discrete_map=country_color)
st.plotly_chart(fig3, use_container_width=True)