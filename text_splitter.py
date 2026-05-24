from langchain_text_splitters import RecursiveCharacterTextSplitter

def text_splitter(text):
    splitter= RecursiveCharacterTextSplitter(
        chunk_size = 100,
        chunk_overlap=20
    )
    return splitter.create_documents([text])