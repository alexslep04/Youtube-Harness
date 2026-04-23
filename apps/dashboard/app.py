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
st.caption(
    "The Vault Browser scaffold is a placeholder for the artifact review gate. "
    "Historian-discovered sources (maps, letters, scans) appear here so you can "
    "decide what gets promoted into the final episode cut."
)
st.markdown(
    "In production, this section will be backed by the `artifact_vault` table "
    "with source metadata, rights status, confidence, and a per-artifact include toggle."
)

artifact_rows = [
    {"name": "Siege map scan", "source": "example.org/map", "vetted": True},
    {"name": "Primary letter excerpt", "source": "example.org/letter", "vetted": False},
]

for row in artifact_rows:
    cols = st.columns([3, 3, 1])
    cols[0].write(row["name"])
    cols[1].write(row["source"])
    cols[2].checkbox("Use", value=row["vetted"], key=row["name"])

st.markdown("---")
st.subheader("Pipeline Flow Status")
st.caption("Legend: 🟡 Running now | 🟢 Completed and waiting for approval")

st.markdown(
    """
<style>
.flow-wrap {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
  margin: 8px 0 4px 0;
}
.flow-node {
  border-radius: 999px;
  padding: 8px 14px;
  color: #111;
  font-weight: 600;
  font-size: 0.86rem;
  border: 1px solid rgba(255, 255, 255, 0.15);
}
.node-running {
  background: #facc15;
}
.node-done-waiting {
  background: #22c55e;
}
.flow-arrow {
  color: #9ca3af;
  font-weight: 700;
}
</style>
<div class="flow-wrap">
  <div class="flow-node node-done-waiting">Historian Pitch</div>
  <div class="flow-arrow">→</div>
  <div class="flow-node node-running">Topic Approval Gate</div>
</div>
""",
    unsafe_allow_html=True,
)
st.caption("Downstream stages (deep research, scripting, animation, edit) begin after the gate is approved.")
