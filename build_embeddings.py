import os
from pypdf import PdfReader
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS

DATA_FOLDER = "data"
VECTORSTORE_FOLDER = "faiss_index"

valid_pdfs = []

# Step 1: Check for valid PDFs
for filename in os.listdir(DATA_FOLDER):
    if filename.lower().endswith(".pdf"):
        pdf_path = os.path.join(DATA_FOLDER, filename)
        try:
            reader = PdfReader(pdf_path)
            _ = reader.pages[0]  # Try reading first page
            valid_pdfs.append(pdf_path)
            print(f"✅ Valid PDF: {filename}")
        except Exception as e:
            print(f"❌ Invalid PDF skipped: {filename} ({e})")

if not valid_pdfs:
    print("❌ No valid PDFs found. Exiting.")
    exit()

# Step 2: Load PDF content
all_docs = []
for pdf_path in valid_pdfs:
    loader = PyPDFLoader(pdf_path)
    try:
        documents = loader.load()
        all_docs.extend(documents)
        print(f"📄 Loaded {pdf_path} successfully")
    except Exception as e:
        print(f"❌ Failed to load {pdf_path}: {e}")

# Step 3: Split text into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = text_splitter.split_documents(all_docs)

# Step 4: Free Embeddings (HuggingFace)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Step 5: Create FAISS vector database
vectorstore = FAISS.from_documents(docs, embeddings)

# Step 6: Save FAISS index
vectorstore.save_local(VECTORSTORE_FOLDER)
print(f"🎉 Embeddings created and saved in '{VECTORSTORE_FOLDER}' folder!")
