import streamlit as st
from groq import Groq

def inicializar_estado():
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []

def mostrar_historial():
    for mensaje in st.session_state.mensajes:
        rol = mensaje["rol"]
        contenido = mensaje["contenido"]
        with st.chat_message(rol):
            st.write(contenido)