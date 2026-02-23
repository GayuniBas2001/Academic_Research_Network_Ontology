import streamlit as st
import json
from SPARQLWrapper import SPARQLWrapper, JSON
import pandas as pd

# Page Config
st.set_page_config(page_title="Academic Knowledge Graph", layout="wide")

# Theme / Title
st.title("🎓 Academic Repository Explorer")
st.markdown("Select a Competency Question from the dropdown to query the ontology.")

# Fuseki Connection
FUSEKI_URL = "http://localhost:3030/ProfessorsKG/sparql" 

def run_sparql(query):
    sparql = SPARQLWrapper(FUSEKI_URL)
    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)
    try:
        results = sparql.query().convert()
        rows = []
        for result in results["results"]["bindings"]:
            row = {}
            for var in results["head"]["vars"]:
                if var in result and "value" in result[var]:
                    value = result[var]["value"]
                    # Extract last part of URI and clean formatting
                    row[var] = value.split('/')[-1].replace('_', ' ')
                else:
                    row[var] = None
            rows.append(row)
        return pd.DataFrame(rows)
    except Exception as e:
        st.error(f"Error: {e}")
        return None

# 1. Load Queries from JSON
with open('queries.json', 'r') as f:
    queries_dict = json.load(f)

# 2. Dropdown Menu
st.sidebar.header("Navigation")
selection = st.sidebar.selectbox("Choose a Competency Question", list(queries_dict.keys()))

# 3. Main Display
st.subheader(selection)
current_query = queries_dict[selection]

# Display the SPARQL for educational transparency
with st.expander("View SPARQL Query"):
    st.code(current_query, language="sparql")

if st.button("Execute Query"):
    with st.spinner("Querying Fuseki..."):
        df = run_sparql(current_query)
        
        if df is not None:
            if df.empty:
                st.warning("Query executed successfully, but no results were found.")
            else:
                st.success(f"Found {len(df)} results")
                # Data cleaning for better display
                st.dataframe(df, use_container_width=True)
        else:
            st.error("Failed to retrieve data.")

# Footer
st.divider()
st.caption("Developed for Semantic Web Mini Project 2026")