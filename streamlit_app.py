import streamlit as st
import pandas as pd
from pathlib import Path


from src.data_processing import load_data, get_basic_info, sample_rows
from src.utils import human_readable_bytes


st.set_page_config(page_title="Weekend Project — Data Explorer", layout="wide")


# Sidebar
with st.sidebar:
	st.header("Project info")
	st.markdown("""
	**weekend_project**

	- Upload CSV or JSON
	- See dataset stats
	- Preview first rows
	""")


# Main section
title_col, logo_col = st.columns([8, 2])
with title_col:
	st.title("Weekend Project — Data Explorer")
	st.markdown("Upload a CSV or JSON file to explore basic info.")
with logo_col:
	logo_path = Path("assets/logo.png")
	if logo_path.exists():
		st.image(str(logo_path), width=120)


uploaded_file = st.file_uploader("Upload CSV or JSON", type=["csv", "json"])


if uploaded_file:
	df = load_data(uploaded_file)
	info = get_basic_info(df)

	st.subheader("Dataset overview")
	c1, c2, c3, c4 = st.columns(4)
	c1.metric("Rows", info["rows"])
	c2.metric("Columns", info["cols"])
	c3.metric("Memory", human_readable_bytes(info["memory_bytes"]))
	c4.metric("Missing cols", sum(1 for v in info["missing_counts"].values() if v > 0))

	st.subheader("First 10 rows")
	st.dataframe(sample_rows(df, 10))
else:
	st.info("Upload a file to get started.")
