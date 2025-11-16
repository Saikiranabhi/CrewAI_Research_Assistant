import streamlit as st
from agents.reader_agent import ReaderAgent
from agents.analyst_agent import AnalystAgent
from agents.presenter_agent import PresenterAgent

st.set_page_config(page_title="AI Research Team", page_icon="🧠", layout="wide")
st.title("🧠 AI Research Team — CrewAI + Gemini + FAISS")

uploaded_pdf = st.file_uploader("📄 Upload a Research Paper (PDF)", type=["pdf"])

if uploaded_pdf:
    with open("uploaded_paper.pdf", "wb") as f:
        f.write(uploaded_pdf.read())

    st.info("🔍 Step 1: Reader Agent extracting key points...")
    reader = ReaderAgent()
    text = reader.run("uploaded_paper.pdf")

    st.success("✅ Reader Agent completed!")

    st.info("🧠 Step 2: Analyst Agent analyzing context...")
    analyst = AnalystAgent()
    analysis = analyst.run(text)
    st.success("✅ Analyst Agent completed!")

    st.info("🗣️ Step 3: Presenter Agent summarizing findings...")
    presenter = PresenterAgent()
    summary = presenter.run(analysis)
    st.success("✅ Presenter Agent completed!")

    st.markdown("### 🧾 Final Summary")
    st.write(summary)
