from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import vector_stores
from openai.resources import VectorStores

load_dotenv(override=True)


urls = [
    "https://lilianweng.github.io/posts/2023-06-23-agent/",
    "https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/",
    "https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/",
]

docs = [WebBaseLoader(url). load() for url in urls]
docs_list = [item for sublist in docs for item in sublist]
text_splitter = RecursiveCharacterTextSplitter().from_tiktoken_encoder(
    chunk_size=250, chunk_overlap=0
)
doc_split = text_splitter.split_documents(docs_list)

vector_stores = Chroma.from_documents(
    documents=doc_split,
    embedding=OpenAIEmbeddings(),
    collection_name="rag_chroma",
    persist_directory="./chroma_db",
)

retriever = vector_stores.as_retriever(
    collection_name="rag_chroma",
    persist_directory="./chroma_db",
    embedding=OpenAIEmbeddings(),
)

def main():
    print(docs_list[1])

# uv run -m retrieval.ingestion
if __name__ == "__main__":
    main()

