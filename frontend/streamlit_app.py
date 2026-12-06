import os
import streamlit as st
import requests

# Get backend URL from environment variables or Streamlit secrets
BACKEND_URL = os.getenv("BACKEND_URL")

if not BACKEND_URL:
    try:
        BACKEND_URL = st.secrets["BACKEND_URL"]
    except Exception:
        BACKEND_URL = "http://localhost:8000"

API_URL = f"{BACKEND_URL.rstrip('/')}/chat"



st.set_page_config(
    page_title="EngiMind",
    page_icon="🧠",
    layout="wide"
)

API_URL = "http://localhost:8000/chat"


# -------------------------------
# CUSTOM STYLING
# -------------------------------

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #161b22;
}

h1 {
    color: #58a6ff;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# SESSION STATE
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:

    st.title("🧠 EngiMind")

    st.caption("AI Engineering Knowledge Assistant")

    st.divider()

    st.subheader("Engineering Domains")

    domains = [
        "General Engineering",
        "Python",
        "Machine Learning",
        "Deep Learning",
        "API Development",
        "System Design"
    ]

    selected_domain = st.selectbox(
        "Choose your domain",
        domains
    )

    st.divider()

    if st.button("Clear Conversation", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.caption("Powered by Nugen Intelligence")


# -------------------------------
# MAIN INTERFACE
# -------------------------------

st.title("EngiMind")

st.markdown(
    "### Your AI-powered engineering companion."
)

st.write(
    "Ask technical questions, debug code, explore algorithms "
    "and understand software architecture."
)

st.divider()


# -------------------------------
# DISPLAY CHAT HISTORY
# -------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "metrics" in message:

            metrics = message["metrics"]

            st.caption(
                f"Confidence: {metrics.get('confidence', 'N/A')} | "
                f"Latency: {metrics.get('latency', 'N/A')} sec | "
                f"Tokens: {metrics.get('total_tokens', 'N/A')}"
            )


# -------------------------------
# CHAT INPUT
# -------------------------------

question = st.chat_input(
    "Ask EngiMind anything about engineering..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)

    history = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in st.session_state.messages[:-1]
    ]

    with st.chat_message("assistant"):

        with st.spinner("EngiMind is thinking..."):

            try:

                response = requests.post(
                    API_URL,
                    json={
                        "question": (
                            f"Focus domain: {selected_domain}\n\n"
                            f"Question: {question}"
                        ),
                        "history": history
                    },
                    timeout=130
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]

                st.markdown(answer)

                st.caption(
                    f"Confidence: {result['confidence']} | "
                    f"Latency: {result['latency']} sec | "
                    f"Tokens: {result['total_tokens']}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "metrics": result
                })

            except requests.exceptions.RequestException as e:

                st.error(f"Unable to connect to EngiMind: {e}")