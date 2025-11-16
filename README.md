# 🧠 AI Research Team - Multi-Agent Research Paper Analyzer

A sophisticated multi-agent system powered by **CrewAI**, **Google Gemini**, and **FAISS** that automatically extracts, analyzes, and summarizes research papers using intelligent AI agents.

## 🌟 Features

- **📄 PDF Text Extraction**: Automatically extracts content from research papers
- **🔍 Semantic Memory**: Uses FAISS vector database for intelligent context retrieval
- **🤖 Multi-Agent System**: Three specialized AI agents working together:
  - **Reader Agent**: Extracts and stores key points from research papers
  - **Analyst Agent**: Compares and analyzes insights using semantic search
  - **Presenter Agent**: Generates structured summaries and presentations
- **🚀 Powered by Google Gemini**: Leverages advanced AI for deep analysis
- **💻 Streamlit Interface**: User-friendly web application
- **🐳 Docker Support**: Easy deployment with containerization

## 📋 Prerequisites

- Python 3.10+
- Google Gemini API Key
- Docker (optional, for containerized deployment)

## 🛠️ Installation

### Local Setup

1. **Clone the repository**
```bash
git clone https://github.com/Saikiranabhi/ai-research-team.git
cd ai-research-team
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.0-flash
FAISS_INDEX_PATH=./memory/faiss_index
```

5. **Run the application**
```bash
streamlit run main.py
```

The app will open at `http://localhost:8501`

### Docker Setup

1. **Build the Docker image**
```bash
docker build -t ai-research-team .
```

2. **Run the container**
```bash
docker run -p 8501:8501 \
  -e GOOGLE_API_KEY=your_gemini_api_key_here \
  ai-research-team
```

Access the app at `http://localhost:8501`

## 📂 Project Structure

```
ai-research-team/
├── agents/
│   ├── reader_agent.py       # PDF extraction and memory storage
│   ├── analyst_agent.py      # Context analysis and comparison
│   └── presenter_agent.py    # Summary generation
├── memory/
│   ├── faiss_memory.py       # FAISS vector database implementation
│   └── faiss_index/          # Stored embeddings (auto-generated)
├── utils/
│   ├── pdf_loader.py         # PDF text extraction utility
│   └── gemini_client.py      # Google Gemini API client
├── main.py                   # Streamlit application
├── requirements.txt          # Python dependencies
├── Dockerfile               # Docker configuration
├── .dockerignore            # Docker ignore patterns
├── .gitignore              # Git ignore patterns
└── README.md               # Project documentation
```

## 🚀 Usage

1. **Upload a Research Paper**: Click the file uploader and select a PDF research paper
2. **Reader Agent Processing**: Extracts key points and stores them in FAISS memory
3. **Analyst Agent Processing**: Compares with previous papers and analyzes differences
4. **Presenter Agent Processing**: Generates a structured summary
5. **View Results**: Read the final comprehensive summary

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GOOGLE_API_KEY` | Google Gemini API key | Required |
| `GEMINI_MODEL` | Gemini model version | `gemini-2.0-flash` |
| `FAISS_INDEX_PATH` | Path to FAISS index storage | `./memory/faiss_index` |

### Customization

**Change Gemini Model**: Edit `utils/gemini_client.py`
```python
def gemini_generate(prompt, model="gemini-1.5-pro", retries=3):
```

**Adjust Memory Search**: Modify `top_k` parameter in `agents/analyst_agent.py`
```python
similar_texts = self.memory.search(extracted_text, top_k=5)
```

## 📊 How It Works

### 1. Reader Agent
- Extracts text from uploaded PDF using PyMuPDF
- Generates embeddings using Sentence Transformers
- Stores embeddings in FAISS vector database
- Maintains text metadata for retrieval

### 2. Analyst Agent
- Performs semantic search on FAISS index
- Retrieves top-k similar research excerpts
- Uses Gemini to compare and analyze differences
- Identifies patterns and similarities across papers

### 3. Presenter Agent
- Takes analysis results from Analyst Agent
- Generates structured, presentation-ready summary
- Formats findings in clear, organized manner

## 🤝 Technologies Used

- **[CrewAI](https://www.crewai.com/)**: Multi-agent orchestration framework
- **[Google Gemini](https://ai.google.dev/)**: Advanced language model
- **[FAISS](https://github.com/facebookresearch/faiss)**: Vector similarity search
- **[Sentence Transformers](https://www.sbert.net/)**: Text embeddings
- **[Streamlit](https://streamlit.io/)**: Web interface
- **[PyMuPDF](https://pymupdf.readthedocs.io/)**: PDF processing
- **Docker**: Containerization

## ⚠️ Common Issues

### Rate Limiting
If you encounter Gemini API rate limits:
- The app automatically retries with exponential backoff
- Consider using `gemini-1.5-flash` for higher rate limits
- Add delays between processing multiple papers

### Memory Issues
- FAISS index grows with each paper
- To reset: Delete `memory/faiss_index*` files
- Embeddings use ~384 dimensions per text chunk

### PDF Extraction
- Some PDFs may have encoding issues
- Scanned PDFs require OCR (not included)
- Complex layouts may affect text extraction quality

## 📝 Example Papers

The system works best with:
- Academic research papers
- Technical reports
- Scientific publications
- Conference papers

Sample papers are included in `memory/faiss_index_texts.json` for testing.

## 🔒 Security

- Never commit `.env` file with API keys
- Use environment variables for sensitive data
- Rotate API keys regularly
- Limit file upload sizes in production

## 🚧 Roadmap

- [ ] Support for multiple file formats (DOCX, TXT)
- [ ] Batch processing of multiple papers
- [ ] Citation extraction and analysis
- [ ] Export summaries to PDF/DOCX
- [ ] Web scraping for paper retrieval
- [ ] Advanced filtering and search options
- [ ] Integration with academic databases

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- Google Gemini team for the powerful API
- FAISS team for efficient similarity search
- CrewAI community for multi-agent frameworks
- Streamlit for the intuitive web framework

---
