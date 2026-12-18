# Question: Which programming language has the highest average number of stars?

import streamlit as st
from app_model.analytics import RepositoryAnalytics

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Repository Analytics Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run python load_data.py first.")
    st.stop()

text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c not in ["row_id", "id"]]

category = st.sidebar.selectbox(
    "Group by",
    text_columns,
    index=text_columns.index("language")
)

value = st.sidebar.selectbox(
    "Measure",
    number_columns,
    index=number_columns.index("stars")
)

choices = sorted(df[category].dropna().unique())

chosen = st.sidebar.multiselect(
    f"Show these {category} values",
    choices,
    default=choices
)

df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

analytics = RepositoryAnalytics(df)
c1, c2, c3 = st.columns(3)
c1.metric("Repositories", analytics.total_repositories())
c2.metric(f"Average {value}", analytics.average_value(value))
c3.metric(f"Highest {value}", analytics.highest_value(value))
left, right = st.columns(2)

left.subheader(f"Repositories per {category}")
left.bar_chart(df[category].value_counts())

right.subheader(f"Average {value} per {category}")
right.bar_chart(analytics.average_by_category(category, value))

st.subheader(f"Every repository: {value}")
st.line_chart(df[value].reset_index(drop=True))

averages = analytics.average_by_category(category, value)
highest = averages.idxmax()

st.success(f"Highest average {value}: {highest} ({averages.max():.2f})")