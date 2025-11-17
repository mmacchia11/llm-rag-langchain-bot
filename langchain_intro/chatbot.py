import dotenv
from langchain_openai import ChatOpenAI

# Cargar variables de entorno desde .env
dotenv.load_dotenv()

# Modelo moderno equivalente al GPT-3.5-turbo del tutorial
chat_model = ChatOpenAI(
    model="gpt-4o-mini",   # barato, rápido y moderno
    temperature=0
)
