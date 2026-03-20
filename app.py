from pathlib import Path

import streamlit as st

from src.agent import ReActDataAgent


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales_data.csv"


st.set_page_config(page_title="ReAct Data Agent")
st.title("ReAct Data Agent")
st.write("Ask a business question about the sample sales dataset.")


@st.cache_resource
def load_agent() -> ReActDataAgent:
    return ReActDataAgent(DATA_PATH)


agent = load_agent()
question = st.text_input(
    "Ask a question",
    value="Which region has the highest revenue?",
)

if st.button("Run agent"):
    result = agent.run(question)

    st.subheader("Final Answer")
    st.write(result["final_answer"])

    st.subheader("Action Log")
    for step in result["steps"]:
        st.markdown(f"**Thought:** {step['thought']}")
        st.markdown(f"**Action:** `{step['action']}`")
        st.markdown(f"**Observation:** {step['observation']}")
