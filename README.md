# Insurance Chatbot (RAG on PDF)

A Python-based chatbot that uses Retrieval Augmented Generation (RAG) to answer questions about insurance policy documents. The system processes PDF files and uses Ollama with Llama2 for completely local and free AI inference.

## Features

- 📄 PDF document processing and text extraction
- 🧠 Document chunking and embedding generation
- 🤖 Local AI inference with Ollama/Llama2 (completely free)
- 💬 Interactive command-line interface for Q&A
- 🔍 Source document retrieval for answer verification

## Prerequisites

- Python 3.8 or higher
- Ollama installed on your system
- Git (optional, for cloning)

## Setup Instructions

### 1. Install Ollama

1. Visit [https://ollama.ai](https://ollama.ai)
2. Download and install Ollama for your operating system
3. Verify installation by opening a terminal and running:
   ```bash
   ollama --version
   ```

### 2. Download Llama2 Model

After installing Ollama, download the Llama2 model:

```bash
ollama pull llama2
```

_Note: This will download approximately 3.8GB of data and may take several minutes._

### 3. Clone or Download Project

```bash
git clone <repository-url>
cd insurance_chatbot
```

### 4. Set Up Python Environment

#### Option A: Using Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (PowerShell):
venv\Scripts\Activate.ps1

# On Windows (Command Prompt):
venv\Scripts\activate.bat

# On macOS/Linux:
source venv/bin/activate
```

#### Option B: Using Conda

```bash
conda create -n insurance_chatbot python=3.10
conda activate insurance_chatbot
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install ollama PyPDF2 numpy scikit-learn
```

## Usage

### Running the Chatbot

1. **Ensure Ollama is running** (it usually starts automatically after installation)

2. **Run the chatbot with your PDF file**:

   ```bash
   python app.py path/to/your/insurance_policy.pdf
   ```

3. **Start asking questions** about your insurance policy!

### Example Usage

```bash
# Example with a sample PDF
python app.py sample_insurance_policy.pdf

# The program will process the PDF and then prompt you for questions
Enter your question (or 'quit' to exit): What are the coverage limits?
```

## How It Works

1. **PDF Processing**: Extracts text from the uploaded PDF document
2. **Text Chunking**: Splits the document into manageable chunks for processing
3. **Embedding Generation**: Creates vector embeddings using Ollama
4. **Question Processing**: When you ask a question, the system:
   - Generates an embedding for your question
   - Finds the most relevant document chunks
   - Uses Llama2 to generate a contextual answer
   - Shows you the source passages used

## Troubleshooting

### Common Issues

**"ollama: command not found"**

- Ensure Ollama is properly installed and added to your system PATH
- Try restarting your terminal/command prompt

**"Model 'llama2' not found"**

- Run `ollama pull llama2` to download the model
- Check available models with `ollama list`

**Python package errors**

- Ensure you've activated your virtual environment
- Try reinstalling dependencies: `pip install --upgrade -r requirements.txt`

**PDF processing errors**

- Ensure the PDF file exists and is readable
- Try with a different PDF file to isolate the issue

### Performance Tips

- **First run may be slow**: Initial model loading and embedding generation takes time
- **Subsequent questions are faster**: The model stays loaded in memory
- **Large PDFs**: Processing time increases with document size

## Technical Details

- **AI Model**: Llama2 (7B parameters) via Ollama
- **Embeddings**: Ollama embeddings for document retrieval
- **Similarity Search**: Cosine similarity for finding relevant chunks
- **Text Processing**: PyPDF2 for PDF extraction, regex for text cleaning

## Privacy & Cost

- ✅ **Completely free**: No API costs or usage limits
- ✅ **Local processing**: Your documents never leave your machine
- ✅ **No internet required**: Once models are downloaded, works offline

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the chatbot!
