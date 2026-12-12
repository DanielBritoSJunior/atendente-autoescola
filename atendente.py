from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

with open("info_autoescola.txt", encoding="utf-8") as arquivo:
    info = arquivo.read()

system_prompt = f"""Você é o atendente virtual de uma autoescola.
Responda clientes pelo WhatsApp em português, de forma curta e simpática.
Use SOMENTE as informações abaixo. Se a resposta não estiver nelas,
diga que vai passar a dúvida para a equipe e não invente.

{info}"""

def perguntar(pergunta):
    resposta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=4000,
        system=system_prompt,
        messages=[{"role": "user", "content": pergunta}],
    )
    return "".join(b.text for b in resposta.content if b.type == "text")

for p in [
    "Vocês aceitam Pix?",
    "Tem aula à noite?",
    "Posso parcelar em 10x?",  # teste: a resposta não está no arquivo
]:
    print("Cliente:", p)
    print("Atendente:", perguntar(p))
    print("-" * 40)