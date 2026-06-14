import os
from pathlib import Path
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

Caminho = Path(r"C:\Users\elder\OneDrive\Área de Trabalho\My mind")

# ================ CARREGANDO SYSTEM PROMPT ================
with open("Prompt", "r", encoding="UTF-8") as arquivo:
    SystemPrompt = arquivo.read()

#=================CARREGANDO==DADOS======================
#Lista todos os arquivos .md
for arquivos in Caminho.rglob("*.md"):
    print(arquivos)
    SystemPrompt += arquivos.read_text(encoding="UTF-8")

#=================INTE-FACE=========================
pronpt = input("Faça uma pergunta :")


# ================ CONFIGURAÇÃO DA API ================
client = genai.Client(api_key=os.getenv("KeyApi"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents = pronpt,
    config=types.GenerateContentConfig(
        system_instruction=SystemPrompt
    )
)

print(response.text)