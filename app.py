import streamlit as st

st.set_page_config(page_title="Tutor IA Embebidos", page_icon="🤖")

st.title("🎓 Tutor IA de Sistemas Embebidos")
st.caption("Modo offline (sin API)")

# Estado
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrada usuario
user_input = st.chat_input("Escribe tu pregunta...")

# Base de conocimiento simple
base_conocimiento = {
    "definicion": "Un sistema embebido es un sistema computacional diseñado para realizar una función específica dentro de un dispositivo más grande.",
    
    "ejemplos": "Ejemplos comunes: microondas, automóviles, routers, cámaras de seguridad, dispositivos IoT y placas como Arduino o Raspberry Pi.",
    
    "arduino": "Arduino es una plataforma de hardware y software libre basada en microcontroladores, muy usada para prototipos de sistemas embebidos.",
    
    "tiempo real": "Un sistema en tiempo real es aquel que debe responder a eventos dentro de un tiempo límite definido, como sistemas de frenos ABS.",
    
    "componentes": "Un sistema embebido incluye: microcontrolador o microprocesador, memoria, sensores, actuadores y software.",
    
    "iot": "El IoT (Internet de las cosas) conecta sistemas embebidos a internet para intercambiar datos y automatizar procesos."
}

def entender_intencion(pregunta):
    pregunta = pregunta.lower()

    if "qué es" in pregunta or "defin" in pregunta:
        return "definicion"
    elif "ejemplo" in pregunta:
        return "ejemplos"
    elif "arduino" in pregunta:
        return "arduino"
    elif "tiempo real" in pregunta:
        return "tiempo real"
    elif "componentes" in pregunta or "partes" in pregunta:
        return "componentes"
    elif "iot" in pregunta:
        return "iot"
    else:
        return "general"

def responder(pregunta):
    intencion = entender_intencion(pregunta)

    if intencion in base_conocimiento:
        return base_conocimiento[intencion]
    else:
        return f"""
Buena pregunta. En sistemas embebidos, esto se relaciona con el uso de hardware y software especializado.

Puedes preguntarme cosas como:
- ¿Qué es un sistema embebido?
- Ejemplos
- Arduino
- Tiempo real
- IoT
"""

# Procesar
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    respuesta = responder(user_input)

    st.session_state.messages.append({"role": "assistant", "content": respuesta})

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        st.markdown(respuesta)
