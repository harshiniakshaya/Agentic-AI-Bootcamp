## LangChain Data Ingestion & Document Loaders

### Overview

* **Data Ingestion** is the first step in the RAG (Retrieval-Augmented Generation) pipeline:
`Data Ingestion` $\rightarrow$ `Data Transformation (Text Splitting)` $\rightarrow$ `Vector Embeddings` $\rightarrow$ `Vector Store DB` $\rightarrow$ `Retrieval Chain + Prompt Template` $\rightarrow$ `LLM Response`
* **Document Loaders** in LangChain read raw data from specific sources (e.g., TXT, PDF, Web pages, APIs) and convert it into standard LangChain `Document` objects.
* **Document Object Structure**:
* `page_content`: The extracted text body.
* `metadata`: Source information (file path, page number, URL, etc.).



---

### Core Module & Setup

* **Primary Import Path:** `langchain_community.document_loaders`
* **Prerequisites:**
* Jupyter Notebook execution requires `ipykernel`.
* Dependencies installed via `pip install -r requirements.txt`.



---

### Document Loaders Covered

#### 1. TextLoader (`.txt` files)

* **Import:** `from langchain_community.document_loaders import TextLoader`
* **Usage:**
```python
loader = TextLoader("speech.txt")
docs = loader.load()

```


* **Behavior:** Loads the entire text file into a single `Document` object inside a list.

#### 2. PyPDFLoader (`.pdf` files)

* **Import:** `from langchain_community.document_loaders import PyPDFLoader`
* **Dependency:** Requires `pypdf` (`pip install pypdf`).
* **Usage:**
```python
loader = PyPDFLoader("attention.pdf")
docs = loader.load()

```


* **Behavior:** Reads each PDF page as a separate `Document` object within a list. `metadata` contains the source path and page number.

#### 3. WebBaseLoader (Web Scraping)

* **Import:** `from langchain_community.document_loaders import WebBaseLoader`
* **Dependencies:** Requires `bs4` (BeautifulSoup4) (`pip install bs4`).
* **Basic Usage:**
```python
loader = WebBaseLoader(web_paths=("https://example.com",))
docs = loader.load()

```


* **Targeted Parsing / Cleaning (using BeautifulSoup):**
Pass `bs_kwargs` with `bs4.SoupStrainer` to parse specific HTML elements or CSS classes (e.g., removing boilerplate, tags, or headers):
```python
import bs4

loader = WebBaseLoader(
    web_paths=("https://example.com",),
    bs_kwargs=dict(
        parse_only=bs4.SoupStrainer(
            class_=("post-title", "post-content", "post-header")
        )
    ),
)
docs = loader.load()

```



#### 4. ArxivLoader (Academic Papers)

* **Import:** `from langchain_community.document_loaders import ArxivLoader`
* **Dependencies:** Requires `arxiv` and `pymupdf` (`pip install arxiv pymupdf`).
* **Usage:**
```python
loader = ArxivLoader(query="1605.XXXXX", load_max_docs=2)
docs = loader.load()

```


* **Behavior:** Directly fetches research papers from arXiv using a paper ID or search query without needing manual PDF downloads.

#### 5. WikipediaLoader (Wikipedia Search)

* **Import:** `from langchain_community.document_loaders import WikipediaLoader`
* **Dependency:** Requires `wikipedia` (`pip install wikipedia`).
* **Usage:**
```python
loader = WikipediaLoader(query="Generative AI", load_max_docs=2)
docs = loader.load()

```


* **Behavior:** Queries Wikipedia directly and converts search results into `Document` objects containing page content and source URLs.

---

### Required Package Dependencies Summary

| Feature / Loader | Required Package | Installation Command |
| --- | --- | --- |
| Core Community Loaders | `langchain_community` | `pip install langchain_community` |
| PDF Processing | `pypdf` | `pip install pypdf` |
| Web Parsing | `bs4` | `pip install bs4` |
| Arxiv Integration | `arxiv`, `pymupdf` | `pip install arxiv pymupdf` |
| Wikipedia Integration | `wikipedia` | `pip install wikipedia` |