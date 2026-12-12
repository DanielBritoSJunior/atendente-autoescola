# 🚗 Atendente Virtual para Autoescola

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-Haiku%205.5-D97757?logo=anthropic&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

Um atendente virtual que responde dúvidas de clientes de uma autoescola, no tom de uma conversa de WhatsApp: em português, com respostas curtas e simpáticas.

Ele usa a API do **Claude** (Anthropic) e responde **apenas** com base em um arquivo de informações da autoescola. Se a resposta não estiver lá, o atendente não inventa nada: avisa que vai passar a dúvida para a equipe.

---

## ✨ O que ele faz

- 💬 Responde perguntas comuns: preços, horários, formas de pagamento, categorias, documentos
- 📄 Usa um arquivo de texto simples como base de conhecimento, fácil de atualizar sem mexer no código
- 🛡️ Não inventa informação: quando não sabe, encaminha para a equipe
- ⚡ Usa o modelo **Claude Haiku**, rápido e barato, bom para atendimento

## 💡 Exemplo de conversa

> Exemplo ilustrativo; as respostas reais dependem do arquivo de informações.

```text
Cliente: Vocês aceitam Pix?
Atendente: Aceitamos sim! 😊 ...
----------------------------------------
Cliente: Posso parcelar em 10x?
Atendente: Boa pergunta! Vou passar sua dúvida para a nossa equipe, que já te responde. 👍
----------------------------------------
```

## 🧠 Como funciona

```mermaid
flowchart LR
    A[info_autoescola.txt] --> B[System prompt]
    C[Pergunta do cliente] --> D[Claude Haiku]
    B --> D
    D --> E[Resposta curta e simpática]
```

1. O script lê o arquivo `info_autoescola.txt`.
2. Esse conteúdo vai para o *system prompt*, junto com as regras do atendente (falar português, ser breve, não inventar).
3. Cada pergunta do cliente é enviada ao Claude, que responde usando só essas informações.

## 📁 Estrutura do projeto

| Arquivo | Para que serve |
|---|---|
| `atendente.py` | O atendente: monta o prompt e responde a uma lista de perguntas de teste |
| `info_autoescola.txt` | Base de conhecimento: dados, horários, serviços e preços da autoescola |
| `ola_claude.py` | Primeiro teste da API do Claude (um "olá mundo") |
| `.env` | Sua chave da API (não vai para o Git) |

## 🚀 Como rodar

**1. Clone o repositório**

```bash
git clone https://github.com/DanielBritoSJunior/atendente-autoescola.git
cd atendente-autoescola
```

**2. Crie e ative um ambiente virtual**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

**3. Instale as dependências**

```bash
pip install anthropic python-dotenv
```

**4. Configure sua chave da API**

Crie um arquivo `.env` na raiz do projeto:

```env
ANTHROPIC_API_KEY=sua-chave-aqui
```

> 🔑 Você gera a chave em [console.anthropic.com](https://console.anthropic.com/). O `.env` já está no `.gitignore`, então sua chave não vai parar no GitHub.

**5. Rode o atendente**

```bash
python atendente.py
```

## ✏️ Adaptando para outra autoescola

É só editar o `info_autoescola.txt` com os dados da sua autoescola. Para testar outras perguntas, altere a lista no final do `atendente.py`:

```python
for p in [
    "Vocês aceitam Pix?",
    "Tem aula à noite?",
    "Posso parcelar em 10x?",
]:
```

## 🛠️ Tecnologias

- [Python](https://www.python.org/)
- [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

---

Feito por **[Daniel Brito](https://github.com/DanielBritoSJunior)** 🚀
