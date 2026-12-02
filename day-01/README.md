# RAG-Based FAQ Assistant for Online Shopping

## 1. Project Overview

This project implements a simple Retrieval-Augmented Generation (RAG) based FAQ assistant for an online shopping platform.

The assistant retrieves relevant information from a predefined FAQ dataset using ChromaDB and generates answers using a locally running Large Language Model (LLM) through Ollama.

If the requested information is not available in the dataset, the assistant provides a fallback response instead of generating an unsupported answer.

## 2. Project Objectives

- Create an FAQ dataset containing frequently asked customer questions.
- Generate embeddings for FAQ documents.
- Store and retrieve FAQ information using ChromaDB.
- Integrate an LLM to generate natural-language answers.
- Handle questions for which information is unavailable.
- Build an interactive question-answering assistant.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Dataset creation and management |
| ChromaDB | Vector database and retrieval |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| Ollama | Local LLM execution |
| Llama 3.2 (1B) | Answer generation |
| Jupyter Notebook | Development environment |

## 4. Project Structure

```text
ai-training/
│
├── README.md
│
└── day-01/
    ├── assignment 1.ipynb
    └── shopping_faqs.csv
```

The ChromaDB database is generated locally when the notebook runs and is not required to be committed to GitHub.

## 5. FAQ Dataset

The project uses a custom dataset containing 15 frequently asked questions across five categories:

- Delivery
- Returns
- Refunds
- Payments
- Cancellation

Each FAQ contains an ID, category, question, and answer.

## 6. Implementation Workflow

1. Create the FAQ dataset using Pandas.
2. Convert FAQ questions and answers into text documents.
3. Generate embeddings using the Sentence Transformers model.
4. Initialize ChromaDB and create a collection.
5. Store FAQ documents, metadata, and IDs in ChromaDB.
6. Accept a question from the user.
7. Retrieve the most relevant FAQ documents.
8. Pass the retrieved context and user question to Ollama.
9. Generate a response using the Llama 3.2 model.
10. Return a fallback response when the retrieved information is not sufficiently relevant.

## 7. Installation and Execution

### Prerequisites

- Python 3.12
- VS Code with Jupyter support
- Ollama installed

### Install Python dependencies

```bash
pip install pandas chromadb sentence-transformers ollama ipykernel
```

### Download the LLM

```bash
ollama pull llama3.2:1b
```

### Run the project

1. Open the project in VS Code.
2. Open `day-01/assignment 1.ipynb`.
3. Select the Python environment containing the required dependencies.
4. Execute the notebook cells in order.
5. Run the interactive FAQ assistant.
6. Ask questions and review the generated responses.

## 8. Example Questions

- How can I track my order?
- How long does delivery take?
- What payment methods are accepted?
- Can I return a product?
- How long does a refund take?
- Do you sell laptops?

## 9. Expected Behaviour

**When information is available:**

The assistant retrieves relevant FAQ information and generates an answer using the LLM.

**When information is unavailable:**

The assistant returns:

"Sorry, I don't have information about this. Please contact customer support."

## 10. Conclusion

This project demonstrates the basic implementation of a Retrieval-Augmented Generation system by combining vector-based information retrieval with LLM-based answer generation.

It provides a simple customer support assistant that retrieves relevant information from a custom FAQ dataset and generates context-based responses.