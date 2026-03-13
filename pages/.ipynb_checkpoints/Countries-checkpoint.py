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
st.title('Zomato Restaurants - Country Dashboard')
st.write("For people who want to taste the best cuisines of every part of the world.")

# Qty of Restaurants per Country
aux1 = df.loc[:, ['restaurant_id','country']].groupby('country').count().sort_values(by='restaurant_id', ascending=False).reset_index().rename(columns={'country':'Country', 'restaurant_id':'Qty of Restaurants'})
fig1 = px.bar(aux1, x='Country', y='Qty of Restaurants' ,text_auto='.0f', title='Qty of Restaurants per Country', color='Country', color_discrete_map=country_color)
st.plotly_chart(fig1, key='1', use_container_width=True)

# Qty of Cites per Country
aux2 = df.loc[:, ['city','country']].groupby('country').nunique().sort_values(by='city', ascending=False).reset_index().rename(columns={'country':'Country', 'city':'Qty of Cities'})
fig2 = px.bar(aux2, x='Country', y='Qty of Cities' ,text_auto='.0f', title='Qty of Cites per Country', color='Country', color_discrete_map=country_color)
st.plotly_chart(fig2, key='2')

st.divider()

col1, col2 = st.columns(2)

with col1:
    
    # Average of Votes per Country
    aux3 = df.loc[:, ['votes', 'country']].groupby('country').mean().sort_values(by='votes', ascending=False).reset_index().rename(columns={'country':'Country', 'votes':'Votes'})
    fig3 = px.bar(aux3, x='Country', y='Votes', text_auto='.0f', title='Average of Votes per Country', color='Country', color_discrete_map=country_color)
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    
    # Average Cost for 2 per country
    aux4 = df.loc[:, ['country', 'average_cost_for_two']].groupby('country').mean().sort_values(by='average_cost_for_two', ascending=False).reset_index().rename(columns={'country':'Country', 'average_cost_for_two':'Average Cost for Two'})
    fig4 = px.bar(aux4, x='Country', y='Average Cost for Two', text_auto='.0f', title='Average Cost for 2 per country', color='Country', color_discrete_map=country_color)
    st.plotly_chart(fig4, use_container_width=True)