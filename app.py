import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain.agents.agent_types import AgentType

load_dotenv()

st.set_page_config(
    page_title="CSV/Excel Data Analyst Bot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CSV/Excel Data Analyst Bot")
st.caption("Upload your spreadsheet and ask questions in plain English — no SQL or formulas needed.")

# ── SESSION STATE ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "df" not in st.session_state:
    st.session_state.df = None

if "agent" not in st.session_state:
    st.session_state.agent = None

# ── SIDEBAR: FILE UPLOAD ──────────────────────────────────────
with st.sidebar:
    st.header("📂 Upload Your File")
    st.write("Supported: CSV, Excel (.xlsx)")

    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["csv", "xlsx"]
    )

    if uploaded_file:
        # Load file into pandas dataframe
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.session_state.df = df
        st.session_state.messages = []

        # Create LangChain Pandas Agent
        llm = ChatOpenAI(
            model_name="gpt-4o-mini",
            temperature=0
        )

        st.session_state.agent = create_pandas_dataframe_agent(
            llm=llm,
            df=df,
            agent_type=AgentType.OPENAI_FUNCTIONS,
            verbose=False,
            allow_dangerous_code=True
        )

        st.success(f"✅ {uploaded_file.name} loaded!")

        # Show data preview
        st.divider()
        st.subheader("Data Preview")
        st.dataframe(df.head())
        st.write(f"**Rows:** {df.shape[0]} | **Columns:** {df.shape[1]}")

    if st.session_state.df is not None:
        st.divider()
        if st.button("🗑️ Clear and Start Over"):
            st.session_state.messages = []
            st.session_state.df = None
            st.session_state.agent = None
            st.rerun()

# ── MAIN AREA ─────────────────────────────────────────────────
if st.session_state.df is None:
    st.info("👈 Upload a CSV or Excel file from the sidebar to get started.")

    st.subheader("💡 Example Questions You Can Ask")
    col1, col2 = st.columns(2)
    with col1:
        st.write("• What is the total revenue by region?")
        st.write("• Which product had the highest sales?")
        st.write("• Show me monthly revenue trends")
    with col2:
        st.write("• Which month had the lowest performance?")
        st.write("• What is the average customer satisfaction?")
        st.write("• Which region missed its target the most?")

else:
    # ── QUICK CHARTS ──────────────────────────────────────────
    df = st.session_state.df

    st.subheader("📈 Quick Overview")
    col1, col2 = st.columns(2)

    with col1:
        if "Revenue" in df.columns and "Month" in df.columns:
            fig = px.bar(
                df.groupby("Month")["Revenue"].sum().reset_index(),
                x="Month", y="Revenue",
                title="Revenue by Month",
                color_discrete_sequence=["#0068c9"]
            )
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        if "Revenue" in df.columns and "Region" in df.columns:
            fig = px.pie(
                df.groupby("Region")["Revenue"].sum().reset_index(),
                values="Revenue", names="Region",
                title="Revenue by Region"
            )
            st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── CHAT INTERFACE ────────────────────────────────────────
    st.subheader("💬 Ask Questions About Your Data")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_input := st.chat_input("Ask anything about your data..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing data..."):
                try:
                    response = st.session_state.agent.invoke(user_input)
                    answer = response["output"]
                except Exception as e:
                    answer = f"I couldn't process that. Try rephrasing. Error: {str(e)}"

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
