# app/langgraph_agent.py
import os
from openai import OpenAI
from app.embeddings import embed_text
from app.db import query_chunks

def get_client():
    openai_key = os.getenv("OPENAI_API_KEY")
    github_token = os.getenv("GITHUB_TOKEN")

    # Prefer explicit OpenAI key; auto-detect GitHub Models token by prefix
    try:
        if openai_key and not openai_key.startswith("github_"):
            client = OpenAI(api_key=openai_key)
            print("OpenAI client initialized (OpenAI platform)")
            return client

        token = openai_key if (openai_key and openai_key.startswith("github_")) else github_token
        if token:
            client = OpenAI(api_key=token, base_url="https://models.inference.ai.azure.com")
            print("OpenAI-compatible client initialized (GitHub Models)")
            return client

        print(" No valid API key found. Set OPENAI_API_KEY or GITHUB_TOKEN")
        return None
    except Exception as e:
        print(f" Error initializing LLM client: {str(e)}")
        return None


client = get_client()

async def answer_question(question: str, chat_history: list = []):
    if not client:
        return {"answer": "Error: OpenAI client not initialized", "sources": []}

    # Embed the question
    q_emb = embed_text(question)

    # Retrieve top-k chunks
    retrieved = query_chunks(q_emb, k=6)
    context_chunks = retrieved.get("documents", [[]])[0]
    context = "\n".join(context_chunks) if context_chunks else ""

    system_prompt = (
        "You are a helpful assistant. Prefer answering from the provided context. "
        "If the context is empty or insufficient, you may still answer concisely based on your general knowledge, "
        "but include a brief note that the answer is not grounded in the indexed documents. Always be concise."
    )

    user_prompt = (
        f"Context (may be empty):\n{context}\n\n"
        f"Chat history (may help with continuity): {chat_history}\n\n"
        f"Question: {question}\nAnswer:"
    )

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return {
            "answer": resp.choices[0].message.content,
            "sources": retrieved.get("metadatas", [{}])[0]
        }
    except Exception as e:
        return {"answer": f"Error: {str(e)}", "sources": []}
    
async def summarize_context(text: str):
    prompt = f"Summarize the following text concisely:\n\n{text}"

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content
