## LangChain Embedding Techniques

### Overview

* **Vector Embeddings** transform unstructured text into dense numerical floating-point vectors in a high-dimensional continuous vector space.
* **Why Vector Embeddings?**:
  * Enables computers to process human language semantically rather than relying on exact keyword matching.
  * Similar meanings produce vectors with smaller distance (high cosine similarity), while unrelated terms produce distant vectors.
  * Essential core component for **Semantic Search**, **Vector Databases (e.g. Chroma)**, and **RAG (Retrieval-Augmented Generation)** pipelines.
* **Key Methods Across Embedding Providers**:
  * `.embed_query(text)` $\rightarrow$ Generates a single vector embedding for a query string.
  * `.embed_documents([doc1, doc2, ...])` $\rightarrow$ Generates a list of vector embeddings for a list of document strings.

---

### Embedding Providers & Techniques Covered

#### 1. Google Gemini Embeddings (Cloud API)

* **Import Path:** `from langchain_google_genai import GoogleGenerativeAIEmbeddings`
* **Primary Model:** `gemini-embedding-2-preview`
* **Key Features:**
  * High-dimensional cloud-based semantic embeddings powered by Google's Gemini models.
  * **Dynamic Output Dimensionality:** Allows customizing the vector dimension output length using the `output_dimensionality` parameter (e.g., reducing default vector size to `1024`).
* **Usage Example:**
  ```python
  from langchain_google_genai import GoogleGenerativeAIEmbeddings

  # Default initialization
  embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

  # Embed query string
  query_vector = embeddings.embed_query("I'm learning Generative AI")

  # Specifying custom output dimensionality
  embeddings_1024 = GoogleGenerativeAIEmbeddings(
      model="gemini-embedding-2-preview",
      output_dimensionality=1024
  )
  vector_1024 = embeddings_1024.embed_query("Custom dimension embedding")
  ```

* **Vector Database Integration (Chroma)**:
  ```python
  from langchain_community.vectorstores import Chroma

  # Store chunked documents and embeddings into Chroma DB
  db = Chroma.from_documents(final_text_documents, embeddings_1024)

  # Perform similarity search
  results = db.similarity_search("What is Natural Language Processing?")
  ```

---

#### 2. Ollama Embeddings (Local Models)

* **Import Path:** `from langchain_community.embeddings import OllamaEmbeddings` (or `langchain_ollama`)
* **Overview:**
  * Runs LLMs and embedding models locally on device without cloud API dependency or usage costs.
  * Protects data privacy since text processing stays completely local.
* **LLMs vs Dedicated Embedding Models**:
  * **Generative LLMs (e.g., `gemma:2b`)**: Can extract hidden-state vectors for text, suitable for local testing/experimentation.
  * **Dedicated Embedding Models**: Explicitly fine-tuned for semantic similarity and retrieval. Highly recommended for production use.
* **Popular Dedicated Local Embedding Models in Ollama:**
  * `mxbai-embed-large` (334M parameters)
  * `nomic-embed-text` (137M parameters)
  * `all-minilm` (23M parameters)
  * CLI Pull Command: `ollama pull <model_name>`
* **Usage Example:**
  ```python
  from langchain_community.embeddings import OllamaEmbeddings

  # Initialize Ollama embedding model
  embeddings = OllamaEmbeddings(model="gemma:2b")

  # Embed multiple documents locally
  doc_vectors = embeddings.embed_documents([
      "A is the first letter of the English alphabet",
      "B is the second letter of the English alphabet"
  ])

  # Embed single query locally
  query_vector = embeddings.embed_query("What is the second letter?")
  ```

---

#### 3. Hugging Face Embeddings (Open-Source Local Transformer Models)

* **Import Path:** `from langchain_huggingface import HuggingFaceEmbeddings`
* **Key Libraries:**
  * `sentence_transformers`: Underlying library that powers sentence & document embeddings using pre-trained Transformer architectures (BERT, RoBERTa, etc.).
  * `langchain_huggingface`: Official LangChain integration module connecting Hugging Face embeddings with vector stores and retrievers.
* **Overview:**
  * Open-source embedding models running locally without requiring API keys.
  * Optimized for high speed, low latency, and high retrieval benchmarks.
* **Popular Hugging Face Embedding Models:**
  * `all-MiniLM-L6-v2`: Lightweight, fast baseline model (384 dimensions).
  * `BGE` (BAAI General Embeddings): Top-performing retriever models for semantic search.
  * `E5`: Embedding models optimized specifically for query-document retrieval tasks.
* **Usage Example:**
  ```python
  import os
  from langchain_huggingface import HuggingFaceEmbeddings

  # Initialize Hugging Face embedding model
  embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

  # Embed single query
  query_vector = embeddings.embed_query("This is a jupyter notebook")

  # Embed document list
  doc_vectors = embeddings.embed_documents([
      "This is a jupyter notebook",
      "This uses langchain"
  ])
  ```

---

### Comparison Summary Matrix

| Feature / Provider | Google Gemini Embeddings | Ollama Embeddings | Hugging Face Embeddings |
| --- | --- | --- | --- |
| **Execution Environment** | Cloud API | Local (On-device via Ollama) | Local (CPU/GPU via SentenceTransformers) |
| **API Key Required?** | Yes (`GEMINI_API_KEY`) | No | No (Optional `HF_TOKEN`) |
| **Primary Package** | `langchain_google_genai` | `langchain_community` / `langchain_ollama` | `langchain_huggingface` |
| **Popular Models** | `gemini-embedding-2-preview` | `nomic-embed-text`, `mxbai-embed-large`, `gemma:2b` | `all-MiniLM-L6-v2`, `BGE`, `E5` |
| **Key Advantage** | High performance & dynamic dimension output | Complete privacy & zero API cost | Huge open-source ecosystem & offline inference |
| **Best Use Case** | Large-scale cloud applications | Offline/Private local RAG pipelines | High-efficiency local RAG & research benchmarks |
