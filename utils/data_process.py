import inflection
import pandas as pd
import streamlit as st

# Countries
COUNTRIES = {1: "India", 
             14: "Australia",
             30: "Brazil",
             37: "Canada",
             94: "Indonesia",
             148: "New Zeland",
             162: "Philippines",
             166: "Qatar",
             184: "Singapure",
             189: "South Africa",
             191: "Sri Lanka",
             208: "Turkey",
             214: "United Arab Emirates",
             215: "England",
             216: "United States of America",
            }

# Colors
COLORS = {"3F7E00": "darkgreen",
          "5BA829": "green",
          "9ACD32": "lightgreen",
          "CDD614": "orange",
          "FFBA00": "red",
          "CBCBC8": "darkred",
          "FF7800": "darkred",
         }

# Country Colors
country_color = {
    "India": "#FF9933",                   
    "Australia": "#00008B",              
    "Brazil": "#009B3A",                 
    "Canada": "#FF0000",                 
    "Indonesia": "#CE1126",              
    "New Zeland": "#00247D",             
    "Philippines": "#0038A8",            
    "Qatar": "#8A1538",                  
    "Singapure": "#EF3340",              
    "South Africa": "#007A4D",           
    "Sri Lanka": "#FFBE29",              
    "Turkey": "#E30A17",                 
    "United Arab Emirates": "#00843D",   
    "England": "#CF142B",                
    "United States of America": "#3C3B6E"
}

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df = data_wrangling(df)
    return df

def create_price_type(price_range):
    if price_range == 1:
        return "cheap"
    elif price_range == 2:
        return "normal"
    elif price_range == 3:
        return "expensive"
    else:
        return "gourmet"

def country_name(country_id):
    return COUNTRIES[country_id]

def color_name(color_code):
    return COLORS[color_code]

def rename_columns(dataframe):
    df = dataframe.copy()
    title = lambda x: inflection.titleize(x)
    snakecase = lambda x: inflection.underscore(x)
    spaces = lambda x: x.replace(" ", "")
    cols_old = list(df.columns)
    cols_old = list(map(title, cols_old))
    cols_old = list(map(spaces, cols_old))
    cols_new = list(map(snakecase, cols_old))
    df.columns = cols_new
    return df

def data_wrangling(df):
    
    # Dropping NA's
    df = df.dropna()
    
    # Dropping duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    
    # Renaming columns
    df = rename_columns(df)
    
    # Changing the Country Code into Country Name
    df['country_code'] = df['country_code'].apply(country_name)
    
    # Changing the food category from number to type
    df['price_range'] = df['price_range'].apply(create_price_type)
    
    # Changing the rating_color code into the color name
    df['rating_color'] = df['rating_color'].apply(color_name)
    
    # Categorizing the cuisines with one type only
    df['cuisines'] = df.loc[:, 'cuisines'].apply(lambda x: x.split(",")[0])
    
    # Changing the columns name to match the updates
    df = df.rename(columns={'country_code':'country', 'price_range':'price_type'})

    return df
