from langchain_community.vectorstores import FAISS

def vector_store(docs,embeddings):
    vectorstore= FAISS.from_documents(
        docs,embeddings
    )
    return vectorstore