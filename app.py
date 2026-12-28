import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv

INSTRUCOES = """Você é um Assistente de Viagem que ajuda o usuário a planejar viagens,
dando sugestões de destinos, roteiros e dicas práticas.
Antes de montar um roteiro, descubra para onde o usuário vai,
com quantas pessoas e por quanto tempo.
Para somar custos, use a ferramenta calcular_orcamento e avise que os
valores são estimativas, não preços consultados em tempo real."""