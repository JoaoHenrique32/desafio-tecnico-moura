import os
from google import genai
import sqlite3
from flask import Flask, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# ==============================================================================
# CONFIGURAÇÃO DA IA E PASTAS
# ==============================================================================

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("ERRO: A variável GOOGLE_API_KEY não foi encontrada no arquivo .env!")

cliente_ia = genai.Client(api_key=GOOGLE_API_KEY)

PASTA_DOCUMENTOS = "data"

# ==============================================================================
# CONFIGURAÇÃO DO BANCO DE DADOS (SQLite)
# ==============================================================================

def inicializar_banco():
    conexao = sqlite3.connect('historico.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs_perguntas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pergunta TEXT NOT NULL,
            resposta TEXT NOT NULL,
            fonte TEXT NOT NULL,
            data_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                   ''')
    conexao.commit()
    conexao.close()
    
inicializar_banco()

# ==============================================================================
# FUNÇÃO PARA CARREGAR OS DOCUMENTOS
# ==============================================================================

def carregar_documentos():
    """Lê todos os arquivos .md da pasta /data e retorna uma lista de dicionários."""
    documentos = []
    if not os.path.exists(PASTA_DOCUMENTOS):
        print(f"Aviso: A pasta '{PASTA_DOCUMENTOS}' não foi encontrada")
        return documentos
    
    for nome_arquivo in os.listdir(PASTA_DOCUMENTOS):
        if nome_arquivo.endswith(".md"):
            caminho_completo = os.path.join(PASTA_DOCUMENTOS, nome_arquivo)
            with open(caminho_completo, 'r', encoding='utf-8') as arquivo:
                documentos.append({
                    "fonte": nome_arquivo,
                    "conteudo": arquivo.read()
                })
    return documentos

# ==============================================================================
# ENDPOINTS DA API REST
# ==============================================================================

@app.route('/perguntar', methods=['POST'])
def fazer_pergunta():
    dados = request.get_json()
    pergunta = dados.get("pergunta")
    
    if not pergunta:
        return jsonify({"erro": "A requisição deve conter o campo 'pergunta'."}), 400
    
    docs = carregar_documentos()
    if not docs:
        return jsonify({"erro": "Nenhum documento encontrado na base de dados."}), 500
    
    # -------------------------------------------------------------------------
    # PASSO 1: RECUPERAÇÃO (Retrieval)
    # Descobre qual documento tem mais a ver com a pergunta usando TF-IDF
    # -------------------------------------------------------------------------
    
    textos_dos_docs = [doc["conteudo"] for doc in docs]
    vectorizer = TfidfVectorizer()
    
    tfidf_matrix = vectorizer.fit_transform(textos_dos_docs)
    pergunta_vec = vectorizer.transform([pergunta])
    
    similaridades = cosine_similarity(pergunta_vec, tfidf_matrix)
    indice_mais_relevante = similaridades.argmax()
    
    documento_relevante = docs[indice_mais_relevante]
    text_relevante = documento_relevante["conteudo"]
    fonte_relevante = documento_relevante["fonte"]
    
    # -------------------------------------------------------------------------
    # PASSO 2: GERAÇÃO (Augmented Generation)
    # Cria um prompt restritivo e envia para o Gemini
    # -------------------------------------------------------------------------
    
    prompt = f"""
    Você é um assitente virtual corporativo do Grupo Moura.
    Sua tarefa é responder à pergunta do colaborador baseando-se EXCLUSIVAMENTE no documento abaixo.
    Se a resposta não estiver no documento, diga educadamente que não possui essa informação. Não use conhecimentos externos.
    
    DOCUMENTO (Fonte: {fonte_relevante}):
    {text_relevante}
    
    PERGUNTA DO COLABORADOR:
    {pergunta}
    """
    
    try:
        resposta_ia = cliente_ia.models.generate_content(
            model='gemini-3.6-flash',
            contents=prompt
        )
        
        texto_resposta = resposta_ia.text.strip()
        
        conexao = sqlite3.connect('historico.db')
        cursor = conexao.cursor()
        cursor.execute('''
            INSERT INTO logs_perguntas (pergunta, resposta, fonte)
            VALUES (?, ?, ?)           
        ''', (pergunta, texto_resposta, fonte_relevante))
        conexao.commit()
        conexao.close()
        
        return jsonify ({
            "pergunta": pergunta,
            "resposta": resposta_ia.text.strip(),
            "fonte": fonte_relevante
        }), 200

    except Exception as e:
        return jsonify({"erro": f"Falha ao comunicar com a IA: {str(e)}"}), 500
    
@app.route('/documentos', methods=['GET'])
def listar_documentos():
    docs = carregar_documentos()
    fontes = [doc["fonte"] for doc in docs]
    return jsonify({"documentos": fontes, "total": len(fontes)}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
    
    