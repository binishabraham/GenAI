# streamlit using embedding model all-roberta-large-v1 and generation model flan-t5-base
import streamlit as st
from sentence_transformers import SentenceTransformer
from transformers import pipeline
from pinecone import Pinecone,ServerlessSpec
import nltk
import itertools
import random
from langchain_text_splitters import RecursiveCharacterTextSplitter

### Config ###
PINECONE_API_KEY = "pcsk_6fQGYJ_7R6CJUbEAn3TduZcqXnpWFFK2sDbt6RP4EnJBXmqLvYWXcrAwTtTKjx9sRADE3d"
# INDEX_NAME = "rag-llama-flan"
INDEX_NAME = "rag-llama-flan-2"
# PINECONE_ENVIRONMENT = "https://rag-llama-flan-lsu191n.svc.aped-4627-b74a.pinecone.io" - for rag-llama-flan
PINECONE_ENVIRONMENT = "https://rag-llama-flan-2-lsu191n.svc.aped-4627-b74a.pinecone.io"

## Why separate embedding and generation models
# EMBEDDING_MODEL - enables the system to find relevant information
# GENERATION_MODEL - synthesizes the retrieved information into a human-readable answer
# EMBEDDING_MODEL = "nvidia/llama-nemotron-embed-1b-v2"
EMBEDDING_MODEL = "nvidia/llama-3.2-nv-embedqa-1b-v2"
GENERATION_MODEL = "google/flan-t5-base"
TOP_K = 1

def load_embedder():
    return SentenceTransformer(EMBEDDING_MODEL,trust_remote_code=True)

def load_generator():
    return pipeline("text2text-generation", model=GENERATION_MODEL)

def init_pinecone():
    pc = Pinecone(api_key=PINECONE_API_KEY,environment=PINECONE_ENVIRONMENT)
    return pc.Index(INDEX_NAME)

def read_file(file):
    if file.name.endswith(".txt"):
        return file.read().decode("utf-8")
def change_slash_rn_to_slash_n(document_text):
    cleaned_data = document_text.replace('\r\n', '\n')
    return cleaned_data


def load_data_from_file(document_text):
    text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 100
    )
    return text_splitter.split_text(document_text)

def encode_and_save(encoder,pc_index,chunks_iter):
    vectors_to_upsert = []
    for i,chunk in enumerate(chunks_iter):
        embedding = encoder.encode(chunk)
        vectors_to_upsert.append({
            "id": f"chunk_{i}",
            "values":embedding,
            "metadata": {"text":chunk}

        })
    pc_index.upsert(vectors=vectors_to_upsert)

def ask_question(pc_index):
    query = st.text_input("Ask a question")
    print("====Query: ",query)
    if query:
        embeding_model = load_embedder()
        pcone_index = pc_index
        query_embedding = embeding_model.encode([query])[0].tolist()
        qa_model = load_generator()
        results = pcone_index.query(
            vector = query_embedding,
            top_k = 2,
            include_metadata = True
        )
        # Create output using QA model
        context_list = []
        if not results["matches"]:
            print("No relevant context found")
        for match in results["matches"]:
            context_list.append(match["metadata"]["text"])
        context = " ".join(context_list)
        print("Context:",context)
        prompt = f"""Context: {context} Question: {query} Answer:"""
        print("Prompt:",prompt)
        answer = qa_model(prompt,max_new_tokens=256)[0]['generated_text']
        st.subheader("Answer")
        print(answer)
        st.write(answer)

## streamlit app
def main():
    st.set_page_config(page_title="RAG with Pinecone & Flan-T5",layout="wide")
    st.title("📚 Retrieval-Augmented Generation (RAG)")
    encoder = load_embedder()
    pc_index_instance = init_pinecone()
    """file_name = st.file_uploader("Upload TXT", type=["txt"])
    if file_name:
        document_text = read_file(file_name)
        cleaned_text = change_slash_rn_to_slash_n(document_text)
        chunks_iter = load_data_from_file(cleaned_text)
        encode_and_save(encoder=encoder,pc_index=pc_index_instance,chunks_iter=chunks_iter)
    st.success(type(pc_index_instance))"""
    ask_question(pc_index=pc_index_instance)



## Run the app
if __name__ == "__main__":
    main()
