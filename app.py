from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()

# Crear herramientas que el modelo podrá utilizar

search = DuckDuckGoSearchRun()

# Agregar a la lista de herramientas
tools = [search]

model = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature=1.0,
    timeout=None,
    max_tokens=None
).bind_tools(tools)

model_with_tools = model.bind_tools(tools)

# Ejecutar el agente
if __name__ == "__main__":

    response = model_with_tools.invoke("¿Como se llama el creador de Langchain?")
    text = response.content if isinstance(response.content, str) else response.content[0]["text"]
    print(f"Respuesta del agente: {text}")

