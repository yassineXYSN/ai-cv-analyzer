# AI CV analyzer

Upload a CV as a PDF or an image and get back structured data, scores for eight job families and concrete ways to improve it.

```mermaid
flowchart LR
    A["PDF or image"] --> B["Text extraction<br/>PyMuPDF or Tesseract OCR"]
    B --> C["Structured data<br/>LLM through Groq"]
    C --> D["Scores for<br/>8 job families"]
    C --> E["Summary, improvements,<br/>skills gap"]
    C --> F["Interview preparation"]
```

## Run it

You need Python 3.11, [Tesseract](https://github.com/tesseract-ocr/tesseract) for scanned CVs, and a [Groq](https://console.groq.com) API key.

```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
export GROQ_API_KEY=your-key                      # Windows: set GROQ_API_KEY=your-key
uvicorn main:app --reload                         # http://localhost:8000
```

| File | Role |
| --- | --- |
| `main.py` | FastAPI routes: page, upload, health check |
| `cv_analyzer.py` | Extraction, prompts and scoring |
| `index.html` | Single-page interface |

## Stack

Python, FastAPI, PyMuPDF, Tesseract OCR, Groq
