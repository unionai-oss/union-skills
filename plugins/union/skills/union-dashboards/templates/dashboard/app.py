"""Weekly bookings: are bookings on plan this week, and which regions slipped?

Replace the title, the questions and ``load_data`` for each dashboard. The layout pieces come
from ``scheme_ui.py``, which is this dashboard's own copy and may be edited freely.
"""

import pandas as pd
import streamlit as st
from scheme_ui import footer, header, kpi_row

TITLE = "Weekly bookings"

st.set_page_config(page_title=TITLE, layout="wide")


@st.cache_data(ttl=600)
def load_data() -> pd.DataFrame:
    """Read the data this dashboard shows, from where it already lives."""
    raise NotImplementedError("Connect the dashboard to its data.")


header(TITLE, "Are bookings on plan this week, and which regions slipped?")
data = load_data()

kpi_row(
    [
        {"label": "Bookings", "value": data["bookings"].sum(), "kind": "money"},
        {"label": "Plan", "value": data["plan"].sum(), "kind": "money"},
    ]
)
st.bar_chart(data, x="region", y=["bookings", "plan"])

footer(source="where the data comes from")
