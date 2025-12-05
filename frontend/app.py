import streamlit as st
import requests

# Configuration
API_URL = "http://127.0.0.1:8000/translate"

st.set_page_config(page_title="Scalable Translator", page_icon="🌐")

# UI Layout
st.title("🌐 AI Language Translator")
st.markdown("### Production-Grade Translation System")
st.write("This interface is decoupled from the model. It sends requests to a scalable FastAPI backend.")

# Input Area
text_input = st.text_area("Enter text to translate (English -> Tamil):", height=150)

if st.button("Translate"):
    if not text_input.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Connecting to API..."):
            try:
                # The Request: Sending data to your FastAPI backend
                payload = {"text": text_input}
                response = requests.post(API_URL, json=payload)
                
                # Handling Responses
                if response.status_code == 200:
                    data = response.json()
                    st.success("Translation Complete!")
                    st.info(data["translated_text"])
                    
                    # Debug Info (Good for demos)
                    with st.expander("See API Response (Debug)"):
                        st.json(data)
                else:
                    st.error(f"Error {response.status_code}: {response.text}")
            
            except requests.exceptions.ConnectionError:
                st.error("🚨 Could not connect to the Backend API. Is it running?")