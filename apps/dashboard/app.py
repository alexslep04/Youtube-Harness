from __future__ import annotations

import importlib

st = importlib.import_module("streamlit")


st.set_page_config(page_title="AI Documentary Harness", layout="wide")

st.title("AI Armchair Documentary Harness")
st.caption("Starter control plane for topic approval, vault vetting, and HITL toggles")

with st.sidebar:
    st.header("HITL Controls")
    st.toggle("Require topic approval", value=True)
    st.toggle("Pause before deep research", value=False)
    st.toggle("Pause before render", value=False)

st.subheader("Topic Selector (Mandatory Gate)")
topic = st.selectbox(
    "Historian pitches",
    [
        "The Colonel Blood Crown Jewel Heist (1671)",
        "The Great Siege of Malta (1565)",
        "The Portuguese Bank Note Crisis (1920s)",
    ],
)

approval = st.button("Approve Topic")
if approval:
    st.success(f"Approved: {topic}")
else:
    st.info("Awaiting operator approval.")

st.divider()
st.subheader("Vault Browser (Scaffold)")

artifact_rows = [
    {"name": "Siege map scan", "source": "example.org/map", "vetted": True},
    {"name": "Primary letter excerpt", "source": "example.org/letter", "vetted": False},
]

for row in artifact_rows:
    cols = st.columns([3, 3, 1])
    cols[0].write(row["name"])
    cols[1].write(row["source"])
    cols[2].checkbox("Use", value=row["vetted"], key=row["name"])
