
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np

# Knowledge base
knowledge_base = [
    "To reset your password, click Forgot Password on the login page.",
    "You can update your billing information from the account settings.",
    "Users can update their email address in the profile section.",
    "If you cannot log in, check your username and password.",
    "Monthly subscription fees are charged automatically.",
    "You can cancel your subscription from the account dashboard.",
    "Two-factor authentication adds an extra layer of account security.",
    "For payment failures, check whether your card has sufficient balance.",
    "You can download your invoices from the billing history page.",
    "Contact customer support if your account gets locked."
]

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Generate embeddings
embeddings = model.encode(knowledge_base)

# Print embedding shape
print("Embedding matrix shape:", embeddings.shape)

# Convert embeddings to float32
embeddings = np.array(embeddings, dtype=np.float32)

# Normalize embeddings
faiss.normalize_L2(embeddings)

# Create FAISS index
index = faiss.IndexFlatL2(384)

# Add embeddings to index
index.add(embeddings)

# Print total vectors stored
print("Total vectors stored:", index.ntotal)

# Semantic search function
def semantic_search(query, k=3):
    query_embedding = model.encode([query])

    query_embedding = np.array(
        query_embedding, dtype=np.float32
    )

    faiss.normalize_L2(query_embedding)

    distances, indices = index.search(query_embedding, k)

    print(f"\nQuery: {query}")
    print("Rank | Score | Matched Sentence")

    for rank, (distance, idx) in enumerate(
        zip(distances[0], indices[0]), start=1
    ):
        print(
            f"{rank} | {distance:.4f} | {knowledge_base[idx]}"
        )


# Test semantic search
semantic_search("How can I change my password?")
semantic_search("Where can I find my payment invoices?")
semantic_search("I cannot access my account. What should I do?")

# Interactive search loop
while True:
    user_query = input("\nEnter your question (or type 'exit' to quit): ")

    if user_query.lower() == "exit":
        print("Exiting semantic search. Goodbye!")
        break

    semantic_search(user_query)