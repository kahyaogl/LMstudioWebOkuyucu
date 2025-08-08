# pip install requests beautifulsoup4 sentence-transformers openai

import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer, util


# --- 1. Sayfadan metin çekme ---
def get_page_text(url):
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "header", "footer", "nav", "aside"]):
        tag.decompose()
    text = " ".join(soup.stripped_strings)
    return text

# --- 2. Embedding modeli ---
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# --- 3. RAG fonksiyonu ---
def answer_from_url(url, question):
    text = get_page_text(url)
    sentences = [s.strip() for s in text.split(".") if len(s.strip()) > 10]

    sentence_emb = model.encode(sentences, convert_to_tensor=True)
    question_emb = model.encode(question, convert_to_tensor=True)

    hits = util.semantic_search(question_emb, sentence_emb, top_k=3)[0]
    top_contexts = [sentences[hit["corpus_id"]] for hit in hits]

    prompt = f"Aşağıdaki metin sadece şu sayfadan alınmıştır:\n\n{top_contexts}\n\nSoru: {question}\nCevap:"

    # OpenAI client yerine LLM Studio API'sine sorgu yap
    result = llm_studio_query(prompt)
    answer_text = result["choices"][0]["message"]["content"]

    return answer_text, top_contexts


# LLM ile cevap üret
import requests

def llm_studio_query(prompt):
    url = "http://192.168.0.226:1234/v1/chat/completions"  # LLM Studio API endpoint
    headers = {"Content-Type": "application/json"}
    data = {
        "model": "mistralai/mistral-7b-instruct-v0.3",   # Model adın
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 512,
        "temperature": 0.7
    }
    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    return response.json()
