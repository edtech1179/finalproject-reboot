import os
import openai
from django.conf import settings
from pgvector.django import L2Distance

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

def get_embedding(text, model="text-embedding-3-small"):
    text = text.replace("\n", " ")
    return openai.embeddings.create(input=[text], model=model).data[0].embedding

def get_chat_response(messages, model="gpt-4o"):
    response = openai.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.7
    )
    return response.choices[0].message.content

def search_similar_lectures(query_text, limit=3):
    """
    Search for lectures with similar content using pgvector.
    Requires 'lectures' app models to be imported inside to avoid circular imports.
    """
    from lectures.models import Lecture
    
    query_embedding = get_embedding(query_text)
    
    # L2Distance is used for similarity search (smaller distance = more similar)
    return Lecture.objects.order_by(L2Distance('embedding', query_embedding))[:limit]

def generate_rag_response(user_query, context_lectures, chat_history=[]):
    """
    Generate a response using RAG.
    """
    system_prompt = """You are an AI Tutor for Re:Boot, an educational platform.
    Answer the user's question based on the provided lecture context.
    If the answer is not in the context, use your general knowledge but mention that it's outside the current lecture scope.
    Keep the tone encouraging and helpful.
    """
    
    context_text = "\n\n".join([f"Lecture: {l.title}\nSummary: {l.content_summary}" for l in context_lectures])
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "system", "content": f"Context:\n{context_text}"},
    ]
    
    # Add chat history
    for msg in chat_history:
        messages.append({"role": "user" if msg.sender == 'USER' else "assistant", "content": msg.message})
        
    messages.append({"role": "user", "content": user_query})
    
    return get_chat_response(messages)
