import os
import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Medical Assistant", page_icon="🩺", layout="centered")
st.title("Medical Assistant Chat")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! Ask a medical question or upload a PDF document."}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask your medical question...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = requests.post(
            f"{API_BASE_URL}/question",
            json={"question": prompt},
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        answer = data.get("answer", "No response returned")
    except Exception as exc:
        answer = f"Error: {exc}"

    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)

uploaded_file = st.sidebar.file_uploader("Upload a PDF", type=["pdf"])
if uploaded_file is not None:
    if st.sidebar.button("Send PDF"):
        try:
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            response = requests.post(f"{API_BASE_URL}/upload_doc", files=files, timeout=120)
            response.raise_for_status()
            data = response.json()
            message = data.get("message", "Upload completed")
        except Exception as exc:
            message = f"Upload failed: {exc}"

        st.sidebar.success(message)
