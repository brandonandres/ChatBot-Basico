# Chatbot de Sistemas Embebidos (Streamlit)

## Descripción

Este proyecto consiste en un chatbot educativo desarrollado con Streamlit que responde preguntas relacionadas con sistemas embebidos. Funciona completamente en modo offline, utilizando un sistema basado en reglas para interpretar la intención del usuario y generar respuestas coherentes.

El objetivo es simular el comportamiento de un asistente inteligente sin depender de APIs externas o modelos de inteligencia artificial en la nube.

---

## Características

* Interfaz web interactiva desarrollada con Streamlit
* Chat en tiempo real con historial de conversación
* Sistema de detección de intención basado en palabras clave
* Base de conocimiento sobre sistemas embebidos
* Funcionamiento 100% offline
* Fácil de escalar a modelos de IA como Gemini o DeepSeek

---

## Tecnologías utilizadas

* Python 3
* Streamlit

---

## Estructura del proyecto

```
chatbot-embebidos/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Instalación

1. Clonar el repositorio:

```
git clone https://github.com/tu-usuario/chatbot-embebidos.git
cd chatbot-embebidos
```

2. Crear entorno virtual:

```
python3 -m venv venv
```

3. Activar entorno virtual:

```
source venv/bin/activate
```

4. Instalar dependencias:

```
pip install -r requirements.txt
```

---

## Ejecución

Ejecutar el chatbot con el siguiente comando:

```
streamlit run app.py
```

Abrir en el navegador:

```
http://localhost:8501
```

---

## Ejemplos de uso

Puedes realizar preguntas como:

* ¿Qué es un sistema embebido?
* Ejemplos de sistemas embebidos
* ¿Qué es Arduino?
* ¿Qué es un sistema en tiempo real?
* Componentes de un sistema embebido
* ¿Qué es IoT?

---

## Funcionamiento

El chatbot utiliza un enfoque basado en reglas:

1. Analiza la entrada del usuario
2. Detecta la intención mediante palabras clave
3. Consulta una base de conocimiento local
4. Genera una respuesta predefinida

Este enfoque permite simular comportamiento inteligente sin necesidad de modelos de IA externos.

---

## Escalabilidad

El sistema puede ser extendido para integrar:

* Modelos de lenguaje (Gemini, DeepSeek, OpenAI)
* Entrada por voz (speech-to-text)
* Síntesis de voz (text-to-speech)
* Bases de conocimiento más complejas
* Integración con APIs externas

---

## Autor

Brandon Andrés León Caro

---
