from Loader import load_transcript
from text_splitter import text_splitter
from embeddings import create_embeddings
from vector_store import vector_store
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

def chatbot(query):

    model =ChatGroq(model="llama-3.1-8b-instant")

    video_id= "1kFV1Td2BQs"
    text= load_transcript(video_id)
    docs= text_splitter(text)
    embeddings= create_embeddings()
    db= vector_store(docs,embeddings)

    query= input("ask question:")
    result= db.similarity_search(query, k=3)

    context= "\n".join(
        [doc.page_content for doc in result]
    )

    prompt= PromptTemplate(
        template=" give the answer of question based on the context below. context:{context} question:{question}",
        input_variables=["context","question"]
    )

    final_prompt = prompt.invoke({
        "context": context,
        "question": query
    })
    response = model.invoke(final_prompt)
    return response.content
