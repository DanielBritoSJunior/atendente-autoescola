from dotenv import load_dotenv
import anthropic

load_dotenv()  # lê o .env e coloca a chave no ambiente
client = anthropic.Anthropic()  # acha a ANTHROPIC_API_KEY sozinho

resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=4000,
    messages=[
        {"role": "user", "content": "Explique em 2 frases o que é uma API."}
    ],
)

for bloco in resposta.content:
    if bloco.type == "text":
        print(bloco.text)

print(resposta.usage)  # quantos tokens entraram e saíram (é isso que você paga)