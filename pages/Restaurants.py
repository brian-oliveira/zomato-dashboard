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

# -----------------------------------------------------------------

### Page title ###
st.title('Zomato Restaurants - Restaurants Dashboard')
st.write("For people who want to taste the best cuisines of every part of the world.")

st.title('Top 10 Best rating Restaurants')
st.dataframe(
    df.loc[:,['restaurant_name','country', 'city', 'cuisines', 'aggregate_rating', 'average_cost_for_two', 'votes']]
    .sort_values(by=['aggregate_rating', 'votes'], ascending=False)
    .head(10),
    column_config={
        "restaurant_name": "Name",
        "country": "Country",
        "city": "City",
        "cuisines": "Cuisine",
        "aggregate_rating": st.column_config.NumberColumn("Rating", format="%.1f"),
        "average_cost_for_two": st.column_config.NumberColumn("Price for Two", format="%.2f"),
        "votes": "Votes"
    },
    use_container_width=True,
    hide_index=True
)

st.divider()

st.title('Average Rating per Cuisine')

col1, col2 = st.columns(2)

with col1:
    aux1 = df.loc[:,['cuisines','aggregate_rating','votes']].groupby(['cuisines']).mean().sort_values(by=['aggregate_rating', 'votes'],ascending=[False, False]).reset_index().rename(columns={'cuisines':'Cuisines','aggregate_rating':'Average Rating'}).head(10)
    fig = px.bar(aux1, x='Cuisines', y='Average Rating', text_auto='.2s', title='Top 10 Best Cuisines', color_discrete_sequence=['#1A3AA1'])
    st.plotly_chart(fig, use_container_width=True)

with col2:
    aux2 =df.loc[:,['cuisines','aggregate_rating']].groupby(['cuisines']).mean().sort_values(by='aggregate_rating',ascending=False).reset_index().rename(columns={'cuisines':'Cuisines','aggregate_rating':'Average Rating'}).tail(10)
    fig2 = px.bar(aux2, x='Cuisines', y='Average Rating', text_auto='.2s', title='Top 10 Worst Cuisines', color_discrete_sequence=['#D42D11'])
    st.plotly_chart(fig2, use_container_width=True)