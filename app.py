import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Kai", layout="wide")
st.title("🌊 Kai - Tu Asistente IA")

# Leer la API Key desde los secretos de Streamlit
api_key = st.secrets["GEMINI_API_KEY"]

# Configurar Gemini
genai.configure(api_key=api_key)
modelo = genai.GenerativeModel('gemini-1.5-flash')

st.success("✅ Conectado a Gemini. ¡Puedes empezar a hablar con Kai!")

# Inicializar el historial del chat
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Mostrar mensajes anteriores
for msg in st.session_state.mensajes:
    with st.chat_message(msg["rol"]):
        st.markdown(msg["contenido"])

# Input del usuario
if prompt := st.chat_input("Escribe tu mensaje aquí..."):
    # Mostrar mensaje del usuario
    st.session_state.mensajes.append({"rol": "user", "contenido": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generar y mostrar respuesta de la IA
    with st.chat_message("assistant"):
        with st.spinner("Kai está pensando..."):
            respuesta = modelo.generate_content(prompt)
            st.markdown(respuesta.text)
    st.session_state.mensajes.append({"rol": "assistant", "contenido": respuesta.text})
