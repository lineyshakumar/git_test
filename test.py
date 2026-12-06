import streamlit as st

st.set_page_config(page_title="Test")

st.title("STREAMLIT TEST")

st.markdown(
    """
    <div style="background: red; color: white; padding: 30px;">
        THIS SHOULD BE A RED BOX
    </div>
    """,
    unsafe_allow_html=True
)