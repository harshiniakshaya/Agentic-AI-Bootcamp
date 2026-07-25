## LangChain Text Splitters

### Overview

* **Text Splitting** breaks large documents into smaller, semantically meaningful chunks for LLM applications.
* **Why Split Text?**:
  * Prevents exceeding LLM context window boundaries and vector embedding model max token limits.
  * Optimizes search relevance, retrieval precision, and vector storage indexing in RAG pipelines.
* **Core Parameters**:
  * `chunk_size`: Maximum character (or token) count per text chunk.
  * `chunk_overlap`: Number of overlapping characters between consecutive chunks to maintain contextual continuity across split boundaries.

---

### Core Module & Setup

* **Primary Package:** `langchain_text_splitters`
* **Import Path:** `from langchain_text_splitters import <SplitterClass>`
* **Key Common Methods Across Splitters:**
  * `.split_documents(documents)` $\rightarrow$ Accepts a list of `Document` objects and returns a list of split `Document` objects (preserving source metadata).
  * `.create_documents([text_string])` $\rightarrow$ Accepts raw text string(s) and returns a list of `Document` objects.
  * `.split_text(text)` $\rightarrow$ Accepts raw text (or JSON dict) and returns a list of string chunks.

---

### Text Splitters Covered

#### 1. RecursiveCharacterTextSplitter (Recommended for General Text)

* **Import:** `from langchain_text_splitters import RecursiveCharacterTextSplitter`
* **Mechanism:** Recursively tries a hierarchy of separators in order: `["\n\n", "\n", " ", ""]` until chunks fit within `chunk_size`.
* **Behavior:**
  * Prioritizes keeping higher-level structures (paragraphs, then sentences, then words) intact before falling back to character-level splits.
  * Ensures maximum contextual integrity.
* **Usage:**
  ```python
  from langchain_text_splitters import RecursiveCharacterTextSplitter

  text_splitter = RecursiveCharacterTextSplitter(
      chunk_size=500,
      chunk_overlap=50
  )

  # Splitting Document objects (e.g. loaded from PyPDFLoader/TextLoader)
  final_documents = text_splitter.split_documents(documents)

  # Splitting raw text string into Document objects
  docs = text_splitter.create_documents([raw_text_string])
  ```
* **Best Use Case:** Recommended default for prose, articles, PDFs, and unstructured text in RAG applications.

#### 2. CharacterTextSplitter (Fixed Separator Splitting)

* **Import:** `from langchain_text_splitters import CharacterTextSplitter`
* **Mechanism:** Splits text sequentially using a single specified separator (default: `"\n\n"`).
* **Behavior:**
  * Simple and fast, but lacks recursive fallback logic.
  * **Warning behavior:** If a text segment between separators exceeds `chunk_size`, it will create a chunk larger than `chunk_size` and emit a warning (`Created a chunk of size X, which is longer than the specified Y`).
* **Usage:**
  ```python
  from langchain_text_splitters import CharacterTextSplitter

  text_splitter = CharacterTextSplitter(
      separator="\n\n",
      chunk_size=100,
      chunk_overlap=20
  )
  final_documents = text_splitter.split_documents(documents)
  ```
* **Best Use Case:** Fast, simple splitting when document structure is clean and uniform, or when splitting on explicit single delimiters.

#### 3. HTMLHeaderTextSplitter (Structure-Aware HTML Splitting)

* **Import:** `from langchain_text_splitters import HTMLHeaderTextSplitter`
* **Mechanism:** Splits HTML content based on targeted HTML header tags (e.g., `<h1>`, `<h2>`, `<h3>`).
* **Behavior:**
  * Preserves document structural hierarchy by attaching active heading titles to the `metadata` dictionary of each extracted `Document`.
* **Usage:**
  ```python
  from langchain_text_splitters import HTMLHeaderTextSplitter

  headers_to_split_on = [
      ("h1", "Header 1"),
      ("h2", "Header 2"),
      ("h3", "Header 3")
  ]

  html_splitter = HTMLHeaderTextSplitter(headers_to_split_on)

  # Split HTML string content
  html_header_splits = html_splitter.split_text(html_string)

  # Split directly from Web URL
  url_splits = html_splitter.split_text_from_url("https://example.com/article")
  ```
* **Best Use Case:** Scraping web pages, documentation sites, and HTML content where heading context must be retained for vector indexing.

#### 4. RecursiveJsonSplitter (Structure-Aware JSON Splitting)

* **Import:** `from langchain_text_splitters import RecursiveJsonSplitter`
* **Mechanism:** Recursively traverses nested JSON structures (objects, arrays, key-value pairs) to keep chunks within size limits.
* **Key Parameter:** `max_chunk_size` (controls maximum byte/character size per JSON chunk).
* **Behavior:**
  * Keeps related key-value pairs and nested structures intact without breaking JSON syntax.
* **Usage:**
  ```python
  from langchain_text_splitters import RecursiveJsonSplitter

  json_splitter = RecursiveJsonSplitter(max_chunk_size=300)

  # 1. Output as list of JSON dictionaries
  json_chunks = json_splitter.split_json(json_data)

  # 2. Output as list of LangChain Document objects
  documents = json_splitter.create_documents(texts=[json_data])

  # 3. Output as list of JSON formatted strings
  text_chunks = json_splitter.split_text(json_data)
  ```
* **Best Use Case:** Processing API responses, JSON configuration files, and structured datasets for LLMs.

---

### Text Splitters Comparison Summary

| Text Splitter | Splitting Strategy / Separators | Metadata Trait | Primary Use Case |
| --- | --- | --- | --- |
| `RecursiveCharacterTextSplitter` | Recursive hierarchy (`["\n\n", "\n", " ", ""]`) | Preserves original source metadata | General documents (PDFs, TXT, Docs) |
| `CharacterTextSplitter` | Single explicit separator (e.g. `"\n\n"`) | Preserves original source metadata | Simple/Delimited text splitting |
| `HTMLHeaderTextSplitter` | Targeted HTML header tags (`<h1>`-`<h6>`) | Adds header context to `metadata` | Scraped web pages & HTML content |
| `RecursiveJsonSplitter` | Recursive object/array key traversal | N/A (converts to dicts/Docs/strings) | API responses & structured JSON |
