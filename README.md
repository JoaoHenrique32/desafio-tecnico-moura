# Assistente Inteligente Corporativo - Grupo Moura

**Desafio Técnico - Estágio em Engenharia de Software e Inteligência Artificial**

Este repositório contém a solução desenvolvida para o processo seletivo do HUB de Dados & IA do Grupo Moura. O projeto consiste em uma API REST construída em Python (Flask) que implementa a arquitetura **RAG (Retrieval-Augmented Generation)** para responder a perguntas baseadas em documentos corporativos fictícios, utilizando um modelo de IA Generativa gratuito.

---

## 🧠 Como o Código Funciona (Arquitetura)

A aplicação foi projetada para garantir que as respostas geradas sejam restritas ao conhecimento da empresa, evitando "alucinações" do modelo de linguagem. O fluxo ocorre em quatro etapas principais:

1. **Carregamento (Data Ingestion):** A API lê os documentos corporativos no formato `.md` ou `.txt` armazenados no diretório local `/data`.
2. **Recuperação (Retrieval):** Quando uma pergunta é recebida via POST, o sistema utiliza a técnica de Vetorização Term Frequency-Inverse Document Frequency (TF-IDF) da biblioteca `scikit-learn` para calcular a similaridade de cosseno. Isso identifica qual documento possui o conteúdo matemático mais relevante para a pergunta.
3. **Geração (Augmented Generation):** O trecho do documento selecionado e a pergunta do usuário são injetados em um *prompt* restritivo. Esse prompt é enviado à API do **Google Gemini (gemini-2.5-flash)**, que formula a resposta em linguagem natural citando obrigatoriamente a fonte.
4. **Persistência:** A pergunta original, a resposta gerada e a fonte utilizada são registradas em um banco de dados relacional local **SQLite** (`historico.db`) para fins de auditoria e log.

---

## 🛠️ Tecnologias Utilizadas

*   **Linguagem:** Python 3.13
*   **Framework Web:** Flask (API REST)
*   **Inteligência Artificial:** Google GenAI SDK (Gemini 3.6 Flash)
*   **Processamento de Linguagem Natural (Busca):** Scikit-Learn
*   **Banco de Dados:** SQLite (Embutido/Sem servidor)

---

## ⚙️ Como Configurar e Rodar o Projeto

### Pré-requisitos
*   Python 3 instalado na máquina.
*   Uma chave de API gratuita do Google AI Studio.

### Passo a Passo

1. **Clone o repositório:**

   ``bash/terminal``

   git clone https://github.com/JoaoHenrique32/desafio-tecnico-moura.git

   cd desafio-tecnico-moura

2.  **Crie e ative um ambiente virtual:**

    No Windows:

    ``Bash/terminal``

    python -m venv venv

    .\venv\Scripts\activate

    No Linux/Mac:

    ``Bash/terminal``

    python3 -m venv venv

    source venv/bin/activate
    
3.  **Instale as dependências:**

    ``Bash/terminal``

    pip install -r requirements.txt
    Configure as Variáveis de Ambiente (Chave de API):
    Para manter a segurança do projeto, a chave de API não está versionada no código. Você precisará criar um arquivo local:

    Crie um arquivo chamado exatamente .env na raiz do projeto.

    Adicione a sua chave do Google neste arquivo, no seguinte formato:
    GOOGLE_API_KEY=sua_chave_gerada_aqui

4.  Inicie o Servidor:

    ``Bash/terminal``

    python app.py

    A API estará rodando localmente em [http://127.0.0.1:5000](http://127.0.0.1:5000).

## 🧪 Como Fazer os Testes
Com a aplicação rodando, você pode testar o fluxo completo enviando requisições HTTP para a API.

Rota: /perguntar (Método POST)
Este é o endpoint principal que processa a pergunta em linguagem natural.

**Exemplo de Requisição via cURL (Terminal):**

``Bash``

curl -X POST http://127.0.0.1:5000/perguntar \
-H "Content-Type: application/json" \
-d "{\"pergunta\": \"Qual é o valor do auxílio creche e como eu peço?\"}"  
Exemplo de Requisição via Postman ou Insomnia:

URL: [http://127.0.0.1:5000/perguntar](http://127.0.0.1:5000/perguntar)

Body (JSON/raw):

JSON
{
    
    "pergunta": "Qual é o valor do auxílio creche e como eu peço?"

}
Exemplo de Resposta de Sucesso (Status ``200 OK``):

JSON
{
    
    "fonte": "faq_beneficios.md",

    "pergunta": "Qual é o valor do auxílio creche e como eu peço?",

    "resposta": "Olá! Como assistente virtual do Grupo Moura, posso te ajudar com essa informação.\n\nDe acordo com a nossa norma interna...\n\n**Valor:** O valor do Auxílio-Creche é de **R$ 650,00 mensais**...\n\n**Como solicitar:** Você deve abrir um chamado no portal MouraTechRH..."
}


Verificando o Banco de Dados

Após realizar algumas perguntas, o arquivo historico.db será gerado automaticamente na raiz do projeto. Você pode visualizá-lo utilizando extensões de leitura de SQLite no VS Code (como SQLite Viewer) ou softwares gerenciadores de banco de dados (como DBeaver) para consultar a tabela logs_perguntas.

Autor: João Henrique Corrêa de Araújo  
