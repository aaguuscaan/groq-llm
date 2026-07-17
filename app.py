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

def inicializar_estado():
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []

def main():
    st.set_page_config(
        page_title="Selector de Modelo de IA",
        page_icon="🤖",
    )

st.sidebar.title("Configuración del Modelo de IA")

MODELOS = {
    "llama 3.1 8B",
    "llama 3.1 70B",
    "Mixtral 8x7B",
}

modelo_seleccionado = st.sidebar.selectbox("Selecciona un modelo de IA", MODELOS)