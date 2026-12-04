# 🍀 TREVO | Aplicativo Mobile

O **TREVO** é um aplicativo mobile gamificado de educação financeira, desenvolvido para prevenir e modular o vício em apostas online (ludopatia digital).

🏆 **Projeto campeão do DemoDay Kickoff (junho de 2025)**, pelo programa Embarque Digital (Porto Digital).

Este repositório reúne o **front-end** (aplicativo em React Native + Expo) e o **backend** (API em FastAPI com a IA Sofia), que rodam juntos com um único comando. Login, cadastro, dias sem apostar, troféus e a avaliação de risco da Sofia já usam a API de verdade.

## 📱 O que o aplicativo oferece?

O aplicativo reúne funcionalidades que incentivam hábitos financeiros mais saudáveis por meio da gamificação:

- **Home:** acompanhamento dos dias sem apostar, nível, moedas e troféus.
- **Missões Diárias:** atividades do dia que dão recompensas.
- **Quiz:** perguntas de educação financeira para acumular pontos e subir de nível.
- **Trilha do Saber:** conteúdos educativos sobre educação financeira.
- **Loja do Avatar:** personalização do avatar com as moedas conquistadas.
- **Troféus:** coleção de conquistas do usuário.
- **Chat com a Sofia:** conversa por palavras-chave e check-in avaliado pela IA do backend, que calcula o nível de risco.
- **Minha Conta:** personalização do perfil e acompanhamento das estatísticas.
- **Pacote Premium:** apresentação dos benefícios disponíveis.

Também foram desenvolvidas as telas de login, cadastro e recuperação de senha, além do fluxo de onboarding.

## 🗂️ Estrutura do projeto

| Pasta | O que tem |
|---|---|
| `/` (raiz) | Front-end: aplicativo em React Native + Expo |
| `src/` | Telas, componentes e serviços do app (`src/api/ClienteApi.js` conversa com o backend) |
| `backend/` | API em FastAPI + IA Sofia (Python) |

## 🛠️ Tecnologias utilizadas

**Front-end**

- **JavaScript:** linguagem utilizada no desenvolvimento do aplicativo.
- **React Native:** criação das interfaces mobile.
- **Expo:** ambiente utilizado para executar e testar o aplicativo.
- **React Navigation:** navegação entre as telas.
- **StyleSheet:** organização dos estilos dos componentes.
- **Expo Linear Gradient:** degradês nas interfaces.
- **Google Fonts:** fontes Inter e Bebas Neue.

**Backend**

- **Python + FastAPI:** API REST.
- **SQLAlchemy + SQLite:** banco de dados local (o arquivo `trevo.db` é criado sozinho).
- **Pydantic:** validação dos dados e configurações.
- **JWT:** autenticação dos usuários.
- **Sofia:** motor de avaliação de risco e recomendação de intervenções.

## 💻 Como executar o projeto

É necessário ter instalado no computador:

- [Node.js (versão LTS)](https://nodejs.org/)
- [Python 3.11 ou mais novo](https://www.python.org/downloads/)
- O aplicativo **Expo Go** no celular (opcional, para testar no celular)

### 1. Instalar (só na primeira vez)

```bash
# Dependências do front-end
npm install

# Ambiente do backend (Windows)
cd backend
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
cd ..
```

> No arquivo `backend/.env`, troque o `SECRET_KEY` por uma chave longa e aleatória.

### 2. Rodar

| Comando | Para que serve |
|---|---|
| `npm run dev` | Liga o backend e o app no navegador **ao mesmo tempo** |
| `npm run api` | Liga só o backend |
| `npx expo start` | Inicia o app e mostra o QR Code para abrir no celular |
| `npx expo start --web` | Abre o app no navegador do computador |

Com o `npm run dev` ligado:

- **App:** http://localhost:8081
- **API:** http://localhost:8000
- **Documentação da API:** http://localhost:8000/docs

> Recuperação de senha: sem e-mail configurado no `.env`, o código aparece no terminal do backend.

## 🤝 Créditos

O **backend** e a **IA Sofia** foram desenvolvidos pelo meu colega de equipe: [CoddeLk/trevo-sofia-backend](https://github.com/CoddeLk/trevo-sofia-backend). Mais detalhes sobre a API estão em [`backend/README.md`](backend/README.md).
