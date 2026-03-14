# 🎤 Voice AI Assistant API

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-green)
![License](https://img.shields.io/badge/license-MIT-blue)
![Status](https://img.shields.io/badge/status-active-success)
![Contributions](https://img.shields.io/badge/contributions-welcome-orange)

Uma **API moderna de Assistente de Voz com Inteligência Artificial**
construída com **FastAPI**, oferecendo autenticação segura, geração de
voz e integração com modelos de IA.

------------------------------------------------------------------------

# 📸 Visão Geral

O **Voice AI Assistant** fornece uma API completa que permite:

-   🤖 Assistentes virtuais
-   🎙️ Sistemas de voz automatizados
-   🧠 Chatbots com voz
-   📱 Backends para aplicações de voz

------------------------------------------------------------------------

# 🚀 Tecnologias

  Tecnologia    Descrição
  ------------- ------------------------------
  Python        Linguagem principal
  FastAPI       Framework para APIs modernas
  SQLAlchemy    ORM para banco de dados
  PostgreSQL    Banco de dados
  Uvicorn       Servidor ASGI
  Passlib       Hash de senhas
  Python-JOSE   Autenticação JWT
  gTTS          Conversão texto para voz
  OpenAI API    Inteligência artificial

------------------------------------------------------------------------

# 📂 Estrutura do Projeto

    voice_ai_assistant_improved/

    ├── main.py
    ├── config.py
    ├── database.py
    ├── models.py
    ├── requirements.txt

    ├── routes/
    │   ├── auth.py
    │   ├── voice.py
    │   ├── dashboard.py

------------------------------------------------------------------------

# ⚙️ Instalação

## 1️⃣ Clonar repositório

``` bash
git clone https://github.com/seu-usuario/voice-ai-assistant.git
cd voice-ai-assistant
```

## 2️⃣ Criar ambiente virtual

### Linux / Mac

``` bash
python -m venv venv
source venv/bin/activate
```

### Windows

``` bash
python -m venv venv
venv\Scripts\activate
```

## 3️⃣ Instalar dependências

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

# 🔑 Variáveis de Ambiente

Crie um arquivo **.env**

    DATABASE_URL=postgresql://user:password@localhost/voice_ai
    SECRET_KEY=your_secret_key
    OPENAI_API_KEY=your_openai_api_key

------------------------------------------------------------------------

# ▶️ Executar aplicação

``` bash
uvicorn main:app --reload
```

Servidor disponível em:

    http://127.0.0.1:8000

------------------------------------------------------------------------

# 📚 Documentação da API

FastAPI gera documentação automaticamente.

Swagger:

    http://127.0.0.1:8000/docs

Redoc:

    http://127.0.0.1:8000/redoc

------------------------------------------------------------------------

# 🔐 Autenticação

O sistema utiliza **JWT Token Authentication**.

Header:

    Authorization: Bearer TOKEN

------------------------------------------------------------------------

# 🎤 Assistente de Voz

Fluxo do sistema:

Usuário envia texto\
↓\
IA gera resposta\
↓\
Resposta convertida para áudio\
↓\
API retorna áudio

Tecnologias usadas:

-   OpenAI
-   gTTS

------------------------------------------------------------------------

# 🛠 Roadmap

Próximas melhorias:

-   Speech‑to‑text (Whisper)
-   WebSocket para voz em tempo real
-   Docker
-   Redis cache
-   Rate limiting
-   Logs estruturados
-   Monitoramento

------------------------------------------------------------------------

# 🤝 Contribuição

Contribuições são bem-vindas.

Fluxo:

Fork → Branch → Commit → Pull Request

------------------------------------------------------------------------

# 📄 Licença

MIT License

------------------------------------------------------------------------

# ⭐ Apoie o Projeto

Se este projeto te ajudou:

⭐ Dê uma estrela no repositório\
🍴 Faça um fork\
🤝 Contribua com melhorias
