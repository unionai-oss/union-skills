"""The scheme app's page: every layout piece on fixed preview numbers.

Run from the scheme folder so Streamlit picks up ``.streamlit/config.toml``:
``streamlit run preview.py``.
"""

import pandas as pd
import streamlit as st
from scheme_ui import SCHEME, footer, header, kpi_row

st.set_page_config(page_title=f"Scheme {SCHEME['name']}", layout="wide")

header(
    f"Scheme {SCHEME['name']} {SCHEME.get('version', '')}".strip(),
    "Scheme preview: fixed numbers that show the colours, number formats and layout.",
)

with st.sidebar:
    st.selectbox("Filter", ["All", "Option A", "Option B"])

kpi_row(
    [
        {"label": "Amount", "value": 1_234_567, "kind": "money", "delta": 0.042},
        {"label": "Count", "value": 8_421, "delta": -0.013},
        {"label": "Rate", "value": 0.873, "kind": "percent"},
        {"label": "Target", "value": 1_200_000, "kind": "money"},
    ]
)

series = pd.DataFrame(
    {"Series A": [3, 4, 6, 5, 7], "Series B": [2, 3, 3, 4, 5], "Series C": [1, 2, 2, 3, 2]},
    index=["Mon", "Tue", "Wed", "Thu", "Fri"],
)
left, right = st.columns(2)
left.subheader("Trend")
left.line_chart(series)
right.subheader("Comparison")
right.bar_chart(series)

st.subheader("Table")
st.dataframe(series, width="stretch")

footer(source="scheme preview")
