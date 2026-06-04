import streamlit as st
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load the hidden variables from your .env file
load_dotenv()

# Grab the keys securely from the environment
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Initialize the client
@st.cache_resource
def init_connection():
    return create_client(SUPABASE_URL, SUPABASE_KEY)

supabase = init_connection()

# --- 2. BUILD THE UI ---
st.set_page_config(page_title="Quoting System Engine", layout="wide")
st.title("Project Quoting & Margin Engine 🏗️")

# Create two tabs for our app
tab1, tab2 = st.tabs(["📊 Live Project Margins", "📦 Materials Catalog"])

with tab1:
    st.header("Quoted vs. Actual Costs")
    st.markdown("This pulls directly from your automated SQL View.")
    
    # Fetch data from the magic view you built
    try:
        margin_response = supabase.table("project_bom_costs").select("*").execute()
        margins = margin_response.data
        
        if margins:
            # Streamlit displays data beautifully as a table
            st.dataframe(margins, use_container_width=True)
            
            # Let's add some quick business intelligence
            total_variance = sum(item['cost_variance'] for item in margins if item['cost_variance'])
            
            # Display a big metric card showing overall profit/loss
            st.metric(
                label="Overall System Cost Variance (Profit/Loss)", 
                value=f"${total_variance:,.2f}",
                delta=f"${total_variance:,.2f}",
                delta_color="normal" if total_variance > 0 else "inverse"
            )
        else:
            st.info("No data in the project_bom table yet. Add some test data in Supabase!")
            
    except Exception as e:
        st.error(f"Could not fetch data. Check your Supabase keys! Error: {e}")

with tab2:
    st.header("Master Materials Catalog")
    
    try:
        # Fetch data straight from your materials table
        materials_response = supabase.table("materials").select("*").execute()
        
        if materials_response.data:
            st.dataframe(materials_response.data, use_container_width=True)
        else:
            st.info("No materials found in the catalog.")
    except Exception as e:
        st.error(f"Error fetching materials: {e}")