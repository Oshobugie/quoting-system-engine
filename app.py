import streamlit as st
from supabase import create_client, Client

# --- 1. SETUP SUPABASE CONNECTION ---
# Replace these with the keys from your Supabase dashboard
SUPABASE_URL = "https://ieolocirdgrwupzlcfgc.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imllb2xvY2lyZGdyd3VwemxjZmdjIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODA0OTIyMTMsImV4cCI6MjA5NjA2ODIxM30.POvVtfdRPdOBrr724dKBrdNypfuZPhRvbVO6ZD6T6sI"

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