from sentence_transformers import SentenceTransformer
from langchain.vectorstores import FAISS
from langchain.embeddings.base import Embeddings
from langchain.prompts import PromptTemplate

# Custom embeddings class
class SentenceTransformerEmbeddings(Embeddings):
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts):
        return self.model.encode(texts, show_progress_bar=False)

    def embed_query(self, text):
        return self.model.encode(text, show_progress_bar=False)

# Load embedding model
embeddings = SentenceTransformerEmbeddings()

# Load FAISS index (without allow_dangerous_deserialization)
vectorstore = FAISS.load_local("faiss_index", embeddings)

# Retriever
retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 1})

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful customer support chatbot. Answer the question using ONLY the context below.
If the answer is not available, reply: "Sorry, I don't know that."

Context:
{context}

Question: {question}

Answer:
"""
)

print("🤖 Support Chatbot Ready! Type 'exit' to quit.\n")

while True:
    question = input("Ask a question: ")

    if question.lower() in ["exit", "quit"]:
        print("👋 Chatbot session ended.")
        break

    docs = retriever.get_relevant_documents(question)

    if docs:
        context = docs[0].page_content
        print("\nAnswer:\n", context, "\n")
    else:
        print("\nAnswer: Sorry, I don't know that.\n")
def get_answer(question):
    response = qa_chain({"query": question})
    return response["result"]

