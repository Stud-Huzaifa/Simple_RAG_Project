"""Placeholder for retrieval, prompts, and language model responses."""



from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )


def create_rag_chain(vectorstore):

    # 1. Initialize Gemini
    llm = ChatGroq(model="openai/gpt-oss-20b",
            temperature=0.2
    )

    # 2. Create retriever
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    # 3. Create prompt
    prompt = ChatPromptTemplate.from_template("""
    You are a helpful YouTube video assistant.

    Answer the user's question using ONLY the context below.

    If the answer is not available in the context,
    clearly say that the video does not provide this information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    # 4. Build RAG chain
    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain
