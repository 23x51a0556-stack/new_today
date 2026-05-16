from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter
def load_retriever():
    with open("data/prompt.txt", "r") as f:
        text = f.read()
    splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    docs = splitter.split_text(text)
    embeddings = HuggingFaceEmbeddings()
    vectorstore = FAISS.from_texts(docs, embeddings)
    return vectorstore.as_retriever()