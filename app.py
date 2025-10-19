import ollama
import PyPDF2
import re
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def extract_text_from_pdf(pdf_path):
    text = ""
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


def embed_texts(texts, model="mxbai-embed-large"):
    embeddings = []
    for t in texts:
        response = ollama.embeddings(model=model, prompt=t)
        embeddings.append(response["embedding"])
    return np.array(embeddings)


def retrieve_relevant_chunks(question, chunks, chunk_embeddings, top_k=3, embed_model="mxbai-embed-large"):
    q_embedding = ollama.embeddings(model=embed_model, prompt=question)["embedding"]
    sims = cosine_similarity([q_embedding], chunk_embeddings)[0]
    top_indices = np.argsort(sims)[::-1][:top_k]
    return [chunks[i] for i in top_indices]


def chat_with_pdf_rag(pdf_path, model_name="llama3", embed_model="mxbai-embed-large"):
    print("📄 Extracting text from PDF...")
    text = extract_text_from_pdf(pdf_path)
    chunks = chunk_text(text)
    print(f"✅ Extracted {len(chunks)} text chunks.")

    print("🧠 Creating local embeddings (this may take a while)...")
    chunk_embeddings = embed_texts(chunks, model=embed_model)
    print("✅ Embeddings created!\n")

    print("🤖 You can now ask questions about the document.")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("Question: ").strip()
        if question.lower() in ["quit", "exit", "q"]:
            print("👋 Goodbye!")
            break

        relevant_chunks = retrieve_relevant_chunks(question, chunks, chunk_embeddings, top_k=3)
        context = "\n\n".join(relevant_chunks)

        prompt = f"""
You are an insurance assistant.
Use ONLY the relevant information below to answer the question clearly and precisely.

--- RELEVANT CONTENT FROM CONTRACT ---
{context}
--- END CONTENT ---

Question: {question}
Concise and helpful answer:
"""

        response = ollama.chat(model=model_name, messages=[{"role": "user", "content": prompt}])
        print("\n💬 Answer:")
        print(response["message"]["content"].strip())
        print("-" * 60)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Local insurance assistant with Ollama (RAG).")
    parser.add_argument("pdf", help="Path to PDF file, e.g: insurance_conditions.pdf")
    parser.add_argument("--model", default="llama3", help="Ollama model for responses (default: llama3)")
    parser.add_argument("--embed", default="mxbai-embed-large", help="Embedding model (default: mxbai-embed-large)")
    args = parser.parse_args()

    chat_with_pdf_rag(pdf_path=args.pdf, model_name=args.model, embed_model=args.embed)
