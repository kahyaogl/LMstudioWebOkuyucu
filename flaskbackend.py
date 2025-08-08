from flask import Flask, request, jsonify, send_from_directory
import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer, util

app = Flask(__name__)

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

def get_page_text(url):
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
        tag.decompose()
    text = " ".join(soup.stripped_strings)
    return text

# Ana sayfa route'u - frontend HTML sayfan
@app.route('/')
def index():
    return send_from_directory('static', 'websorucevap.html')
    # Eğer dosyan 'static' klasöründe değilse:
    # return open("websorucevap.html", "r", encoding="utf-8").read()

# API route'u
@app.route('/api/answer', methods=['POST'])
def answer():
    data = request.json
    url = data.get("url")
    question = data.get("question")
    if not url or not question:
        return jsonify({"error": "url ve question alanları zorunlu"}), 400

    text = get_page_text(url)
    sentences = [s.strip() for s in text.split(".") if len(s.strip()) > 10]

    sentence_emb = model.encode(sentences, convert_to_tensor=True)
    question_emb = model.encode(question, convert_to_tensor=True)

    hits = util.semantic_search(question_emb, sentence_emb, top_k=3)[0]
    top_contexts = [sentences[hit["corpus_id"]] for hit in hits]

    prompt = f"Aşağıdaki metin sadece şu sayfadan alınmıştır:\n\n{top_contexts}\n\nSoru: {question}\nCevap:"

    # LLM Studio API çağrısı
    result = llm_studio_query(prompt)
    answer_text = result["choices"][0]["message"]["content"]

    return jsonify({"answer": answer_text, "context": top_contexts})

# Burada llm_studio_query fonksiyonunu tanımlamalısın, örnek:
import json

def llm_studio_query(prompt):
    import requests
    url = "http://192.168.0.226:1234/v1/chat/completions"  # Senin LLM Studio API adresin
    headers = {"Content-Type": "application/json"}
    data = {
        "model": "mistralai/mistral-7b-instruct-v0.3",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 512,
        "temperature": 0.7
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    app.run(debug=True)
