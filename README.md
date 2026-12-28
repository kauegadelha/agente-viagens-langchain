# Agente de Viagens

Mini projeto em Python com LangChain e Gemini: um agente de terminal que monta roteiros e calcula o orçamento da viagem.

## Funcionalidades
- Memória da conversa
- Ferramenta própria para calcular o orçamento
- Pergunta os dados que faltam antes de montar o roteiro
- Sugere um roteiro dia a dia com o que fazer no destino

## Como rodar
1. `python -m venv venv`
2. `venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. Crie o `.env` com `GEMINI_API_KEY=sua_chave`
5. `python app.py`

## Limitações
- O histórico se perde ao fechar o programa
- Valores estimados não são preços em tempo real
- O roteiro do que fazer no destino se baseia no conhecimento do modelo e pode estar desatualizado