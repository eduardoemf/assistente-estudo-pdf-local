from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain_ollama import OllamaEmbeddings

def load_pdf(path: str):
    """Carrega e retorna os documentos de um PDF."""
    loader = PyPDFLoader(path)
    return loader.load()


def split_documents(docs, chunk_size=1000, chunk_overlap=100):
    """Divide documentos em pedaços menores para indexação."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)


def build_vectorstore(docs, persist_directory="db", use_local=True, local_model="llama3.1:latest"):
    """Cria (ou atualiza) uma base vetorial persistente."""
    if use_local:
        print(f"⚡ Usando embeddings locais com Ollama ({local_model})")
        embeddings = OllamaEmbeddings(model=local_model)
    else:
        print("☁️ Usando embeddings da OpenAI")
        embeddings = OpenAIEmbeddings()

    vectorstore = Chroma.from_documents(
        docs,
        embeddings,
        persist_directory=persist_directory
    )
    return vectorstore



def build_qa_chain(vectorstore, use_local=True, local_model="llama3.1:latest"):
    """
    Cria o pipeline de perguntas e respostas.
    - use_local=False → usa OpenAI (modelo pago).
    - use_local=True → usa Ollama (modelo local).
    """
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    if use_local:
        print(f"⚡ Usando modelo local via Ollama: {local_model}")
        llm = Ollama(model=local_model)
    else:
        print("☁️ Usando modelo pago (OpenAI gpt-4o-mini)")
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    return RetrievalQA.from_chain_type(llm=llm, retriever=retriever)


if __name__ == "__main__":
    # 1. Carregar PDF
    documents = load_pdf(r"pdfs//engenharia_de_requisitos_software_orientado_ao_negocio.pdf")

    # 2. Dividir em chunks
    chunks = split_documents(documents)

    # 3. Criar (ou carregar) base vetorial persistente
    vectorstore = build_vectorstore(chunks, persist_directory="db")

    # 4. Construir cadeia de QA
    qa = build_qa_chain(vectorstore)

    # 5. Fazer perguntas
    pergunta = "Quais são os principais pontos do capítulo 2?"
    resposta = qa.run(pergunta)

    print(f"\n❓ Pergunta: {pergunta}")
    print(f"💡 Resposta: {resposta}")
