import streamlit as st
from ChatBot import chatbot
import warnings
warnings.filterwarnings("ignore")

from transformers.utils import logging
logging.set_verbosity_error()


st.title("Youtube ChatBot")
question = st.text_input("Ask question")

if st.button("submit"):
        if question:

         with st.spinner("Generating Answer..."):
            response = chatbot(question)

            st.write(response)