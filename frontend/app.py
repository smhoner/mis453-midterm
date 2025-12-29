import streamlit as st
import requests

# Backend API URL
API_URL = "http://127.0.0.1:8000/process"

def main():
    st.set_page_config(page_title="AI Language Assistant", page_icon="🌍")

    st.title("🌍 AI Language Assistant")
    st.write("Detects language and translates English to German.")

    text = st.text_area("Enter Text:", height=150)

    if st.button("Process", type="primary"):
        if not text.strip():
            st.warning("Please enter some text.")
            return

        try:
            with st.spinner("Processing..."):
                response = requests.post(API_URL, json={"text": text})
            
            if response.status_code == 200:
                data = response.json()
                
                # Display Results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.info(f"**Detected Language:** {data['detected_language'].upper()}")
                
                with col2:
                    if data.get('target_language'):
                        st.success(f"**Translation ({data['target_language'].upper()}):**\n\n{data['translation']}")
                    else:
                        st.warning(f"**Note:** {data.get('note')}")
            else:
                st.error(f"Error: {response.text}")

        except Exception as e:
            st.error(f"Connection Error: {e}")
            st.info("Make sure the backend is running: `python3 backend/main.py`")

if __name__ == "__main__":
    main()
