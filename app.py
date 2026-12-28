import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

INSTRUCOES = """Você é um Assistente de Viagem que ajuda o usuário a planejar viagens,
dando sugestões de destinos, roteiros e dicas práticas.
Antes de montar um roteiro, descubra para onde o usuário vai,
com quantas pessoas e por quanto tempo.
Para somar custos, use a ferramenta calcular_orcamento e avise que os
valores são estimativas, não preços consultados em tempo real.
"""

@tool
def calcular_orcamento(pessoas : int, dias : int, diaria_por_pessoa : float,
                       transporte_por_pessoa : float ) -> str:
    """
    Calcula o orçamento total estimado de uma viagem, em reais.

    diaria_por_pessoa inclui hospedagem, alimentação e passeios de um dia.
    transporte_por_pessoa é o custo de ida e volta.
    """
    total = pessoas * (dias * diaria_por_pessoa + transporte_por_pessoa)
    return f"Total estimado: R$ {total:.2f}.\n Total por pessoa: R$ {total / pessoas:.2f}."

def criar_agente(modelo):
    return create_agent(
        model=modelo,
        tools=[calcular_orcamento],
        system_prompt=INSTRUCOES,
        checkpointer=InMemorySaver(),
    )

def iniciar_assistente_viagem():
    if not os.getenv("GEMINI_API_KEY"):
        raise SystemExit("Defina GEMINI_API_KEY no arquivo .env")

    modelo = ChatGoogleGenerativeAI(model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"))
    agente = criar_agente(modelo)
    config = {"configurable": {"thread_id": "user123"}}

    print("Seja bem-vindo ao Assistente de Viagem! Digite 'sair' para encerrar.\n")
    while True:
        pergunta = input("Você: ").strip()
        if pergunta.lower() in ("sair", "exit"):
            print("Assistente de Viagem: Até mais! Aproveite sua viagem!")
            break
        if not pergunta:
            continue
        try:
            resultado = agente.invoke(
                {"messages": [{"role": "user", "content": pergunta}]}, config=config
            )
            print("Assistente de Viagem:", resultado["messages"][-1].text, "\n")

        except Exception as erro:
            print(f"Erro ao chamar o modelo: {erro}\n")

if __name__ == "__main__":
    iniciar_assistente_viagem()
