from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Initialize embedding model
embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Bot Personas
personas = [
    ("bot_A", "I believe AI and crypto will solve all human problems. I love Elon Musk and space."),
    ("bot_B", "I believe tech monopolies destroy society. I criticize AI and billionaires."),
    ("bot_C", "I care about markets, trading, ROI, and finance jargon.")
]

texts = [p[1] for p in personas]
ids = [p[0] for p in personas]

# Create vector DB
vector_db = FAISS.from_texts(
    texts,
    embedding_model,
    metadatas=[{"id": i} for i in ids]
)