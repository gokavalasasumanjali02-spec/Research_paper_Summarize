import streamlit as st
import requests

BACKEND = "http://127.0.0.1:8000"

st.title("📚 Offline RAG Assistant")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:
    if st.button("Upload PDF"):
        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            response = requests.post(
                f"{BACKEND}/upload/",
                files=files,
                timeout=120
            )

            if response.status_code == 200:
                st.success("PDF uploaded successfully!")
                st.json(response.json())
            else:
                st.error(response.text)

        except Exception as e:
            st.error(f"Backend not reachable:\n{e}")

st.divider()

# Ask question
question = st.text_input("Ask a question")

if st.button("Ask"):
    try:
        response = requests.post(
            f"{BACKEND}/chat/",
            json={"question": question},
            timeout=120
        )

        if response.status_code == 200:
            st.success("Answer:")
            st.write(response.json()["answer"])
        else:
            st.error(response.text)

    except Exception as e:
        st.error(f"Backend not reachable:\n{e}")