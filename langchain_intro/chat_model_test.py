from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI

chat = ChatOpenAI(model="gpt-4o-mini", temperature=0)

response = chat.invoke("Probando la API!")

print(response.content)
