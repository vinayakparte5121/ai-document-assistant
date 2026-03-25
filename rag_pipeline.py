from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_ollama import OllamaLLM

def build_rag_chain(vector_store):
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    llm = OllamaLLM(model="phi3:mini",
                    temperature=0)


    prompt = ChatPromptTemplate.from_template("""
    Answer ONLY from the context.
    If the answer is not present, say "I don't know".

    Context:
    {context}

    Question:
    {question}
    """)

    return (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
    )