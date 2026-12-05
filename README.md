# YouTube RAG Assistant

A Python application that lets you ask questions about a YouTube video's transcript through a Streamlit interface. It uses retrieval-augmented generation (RAG) to find relevant transcript passages and send them to a language model as context for an answer.

## How it works

1. Enter a YouTube video URL and select **Process Video**.
2. Fetch the video's English transcript using `youtube-transcript-api`.
3. Split the transcript into chunks of 1,000 characters with a 200-character overlap.
4. Generate embeddings locally with `sentence-transformers/all-MiniLM-L6-v2` and store them in ChromaDB.
5. Retrieve the three most relevant chunks for your question.
6. Generate an answer using Groq's `openai/gpt-oss-20b` model through LangChain.

The prompt instructs the model to answer only from the retrieved context and say when the video does not provide the requested information. Answers can still be inaccurate.

## Technology

- **Interface:** Streamlit
- **Transcript extraction:** YouTube Transcript API
- **RAG pipeline:** LangChain
- **Embeddings:** Hugging Face Sentence Transformers
- **Vector database:** ChromaDB
- **Language model provider:** Groq
- **Configuration:** python-dotenv

## Setup

You need Python, pip, an internet connection, and a Groq API key. The first embedding run may download the model.

Clone the repository and enter the application folder:

```powershell
git clone https://github.com/Stud-Huzaifa/Simple_RAG_Project.git
cd Simple_RAG_Project/YouTube_RAG_Assistant
```

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
python -m pip install streamlit langchain-huggingface sentence-transformers langchain-google-genai
```

The second command installs packages imported by the current code that are not yet listed in `requirements.txt`. The Google integration is currently imported but unused; answers use Groq.

Create a `.env` file inside `YouTube_RAG_Assistant` containing:

```dotenv
GROQ_API_KEY=your_groq_api_key_here
```

Do not put quotes around the variable name. The `.env` file is excluded from Git by the project's `.gitignore`.

## Run

From the `YouTube_RAG_Assistant` folder:

```powershell
python -m streamlit run app.py
```

Open the local URL printed in the terminal, normally `http://localhost:8501`.

If your terminal is in the repository root, first run:

```powershell
cd YouTube_RAG_Assistant
```

`main.py` only loads environment variables; it does not launch the interface.

## Usage

1. Paste a standard watch URL such as `https://www.youtube.com/watch?v=VIDEO_ID`.
2. Click **Process Video** and wait for transcript extraction and indexing.
3. Enter a question about the video in the chat input.

Example questions:

- What are the main points discussed in the video?
- How does the speaker explain this topic?
- Which examples does the speaker give?

## Project structure

```text
Simple_RAG_Project/
├── README.md
└── YouTube_RAG_Assistant/
    ├── app.py                  # Streamlit interface
    ├── main.py                 # Environment-loading entry point
    ├── requirements.txt        # Dependency list
    └── src/
        ├── transcript.py       # Fetch and join transcript snippets
        ├── text_processing.py  # Split transcript into chunks
        ├── vectorstore.py      # Create embeddings and Chroma storage
        └── rag_chain.py        # Retrieve context and generate answers
```

Local runtime files include `.env` and `chroma_db/`; both are ignored by Git.

## Current limitations

- Videos need an accessible English transcript. Disabled captions or YouTube request restrictions can prevent processing.
- The URL parser currently expects a `watch?v=` URL; shortened, Shorts, and live URLs are not supported directly.
- Transcripts are persisted in a shared Chroma collection. Processing multiple videos can mix their content in later retrieval results.
- The interface does not retain a full conversation history or send previous questions as model context.
- Retrieved transcript passages and your question are sent to Groq to generate an answer.
- Dependency versions are not pinned, and full end-to-end operation has not been verified in this repository review.
