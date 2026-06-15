# LangchainModels

A collection of LangChain implementations demonstrating various AI model integrations including chat models, embeddings, and LLMs.

## Project Structure

- `chatmodels/` - Chat model implementations
  - `chatmodel.py` - Basic chat model setup
  - `chatmodelanthropic.py` - Anthropic Claude integration
  - `chatmodelgoogle.py` - Google Gemini integration
  - `chatmodelhuggingfaceapi.py` - Hugging Face API integration
  - `huggingfacelocal.py` - Local Hugging Face model usage

- `embedding/` - Embedding implementations
  - `docembedding.py` - Document embedding
  - `documentsimilarity.py` - Document similarity comparison
  - `openaiembedding.py` - OpenAI embeddings
  - `opensorceembeddings.py` - Open source embeddings

- `llms/` - LLM implementations
  - `llmdemo.py` - Basic LLM demonstration

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On Unix
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Environment Setup

Create a `.env` file in the project root and add your API keys:

```
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
GOOGLE_API_KEY=your_google_api_key
HUGGINGFACE_API_KEY=your_huggingface_api_key
```

## Usage

Each module can be run independently. For example:

```bash
python chatmodels/chatmodel.py
python embedding/documentsimilarity.py
python llms/llmdemo.py
```

## Dependencies

- langchain
- langchain-core
- langchain-openai
- langchain-anthropic
- langchain-google-genai
- langchain-huggingface
- transformers
- huggingface-hub
- openai
- google-generativeai
- python-dotenv
- numpy
- scikit-learn

## License

This project is for educational purposes.
