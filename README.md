📘 README — LangChain Step 1 (Updated & Functional Version)

Este proyecto sigue el Step 1: Get Familiar With LangChain de un tutorial de RAG/Chatbots, adaptado a versiones modernas de las librerías para evitar incompatibilidades.

La idea en este primer paso es:

Crear un entorno virtual

Instalar dependencias actualizadas

Configurar variables de entorno

Crear la estructura del proyecto

Probar un modelo de chat de OpenAI usando LangChain

Este paso sirve para familiarizarte con LangChain antes de construir un chatbot completo.

🚀 1. Crear entorno virtual (Python 3.12 recomendado)
python3.12 -m venv venv

▶️ 2. Activar el entorno virtual
source venv/bin/activate

📦 3. Actualizar pip
pip install --upgrade pip setuptools wheel

📥 4. Instalar dependencias necesarias (actualizadas y compatibles)

El tutorial original pedía:

langchain==0.1.0
openai==1.7.2
langchain-openai==0.0.2
langchain-community==0.0.12
langchainhub==0.1.14


➡️ Estas versiones están obsoletas y rompen con el cliente OpenAI nuevo.

✔️ Por eso instalamos versiones modernas:

pip install langchain langchain-openai langchain-community python-dotenv


Estas funcionan con:

OpenAI API Keys modernas (sk-proj-...)

ChatOpenAI actual

schema moderno (invoke())

🔐 5. Crear archivo .env con tu API Key
touch .env


Contenido:

OPENAI_API_KEY="sk-proj-tu-api-key-aqui"

📁 6. Crear estructura del proyecto
mkdir -p langchain_intro

🧪 7. Crear el archivo de prueba del chat model
touch langchain_intro/chat_model_test.py


Contenido:

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

# Modelo económico y rápido
chat = ChatOpenAI(model="gpt-4o-mini", temperature=0)

response = chat.invoke([
    HumanMessage(content="Probando la API. Hola!")
])

print(response.content)

▶️ 8. Ejecutar la prueba

Primero activar el venv si no lo está:

source venv/bin/activate


Ejecutar:

python langchain_intro/chat_model_test.py


Si está todo bien configurado, verás una respuesta como:

Hola! Estoy funcionando correctamente.

⏹️ 9. Desactivar el entorno virtual (opcional)
deactivate

📝 Resumen de lo que hiciste

✔️ Creaste un entorno virtual
✔️ Instalaste dependencias modernas y compatibles
✔️ Configuraste tu .env con la API Key correcta
✔️ Creaste la estructura base del proyecto
✔️ Probaste un modelo de OpenAI usando LangChain
✔️ El primer paso del tutorial ya funciona



🧪 Testeo desde consola (REPL de Python)

Una vez que el entorno virtual está configurado y el archivo chatbot.py correctamente creado, puedes probar el modelo directamente desde la consola de Python.

1. Activar el entorno virtual
source venv/bin/activate

2. Iniciar el intérprete de Python
python

3. Ejecutar el siguiente código dentro del REPL
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_intro.chatbot import chat_model

messages = [
    SystemMessage(content="You're a healthcare assistant. Only answer health questions."),
    HumanMessage(content="What is Medicaid managed care?")
]

chat_model.invoke(messages)

✔️ Respuesta esperada

Si todo está correctamente configurado, deberías obtener un mensaje de este estilo:

AIMessage(content='Medicaid managed care is a system of delivering Medicaid services through private health insurance plans. In this model, state Medicaid programs contract with managed care organizations (MCOs) to provide healthcare services to Medicaid beneficiaries. Under this model, MCOs are responsible for coordinating care, controlling costs, offering preventive services, and maintaining quality standards...')


Esto confirma que:

LangChain está instalado correctamente

chat_model se importó sin errores

La API Key se cargó desde .env

El modelo gpt-4o-mini responde correctamente

La comunicación con OpenAI está funcionando
