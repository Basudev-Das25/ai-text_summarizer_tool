# 🚀 AI Text Summarizer

A full-stack AI-powered text summarization platform that supports large documents, multi-model selection, and adaptive summarization pipelines.

---

## ✨ Features

- 📄 **Text + PDF Input** – Paste text or upload PDF files
- 🧠 **Multi-Model Support** – BART, T5, and Auto selection
- ⚡ **Smart Routing** – Dynamically selects model based on speed/quality preference
- 📚 **Large Document Handling** – Supports 50+ page PDFs using hierarchical summarization
- 🔄 **Parallel Processing** – Faster summarization with concurrent chunk processing
- 📊 **Performance Metrics** – Displays processing time
- 🎨 **Modern UI** – Clean, responsive frontend with loading states and animations
- 📥 **Export Options** – Copy or download summaries

---

## 🧠 Architecture Overview
User Input (Text / PDF)
↓
Text Extraction (if PDF)
↓
Chunking (Adaptive)
↓
Parallel Chunk Summarization (T5/BART)
↓
Hierarchical Aggregation
↓
Final Summary (BART)
↓
Frontend Display


---

## 🛠️ Tech Stack

### Frontend
- Next.js (App Router)
- React
- Axios

### Backend
- FastAPI
- Python

### AI / ML
- HuggingFace Transformers
- BART (facebook/bart-large-cnn)
- T5 (flan-t5-base)

---

## ⚙️ Installation

### 1. Clone Repository
```bash
git clone https://github.com/Basudev-Das25/ai-text-summarizer.git
cd ai-text-summarizer

2. Backend Setup
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows

pip install -r requirements.txt
uvicorn app.main:app --reload
Backend runs at: http://localhost:8000

3. Frontend Setup
cd frontend
npm install
npm run dev
Frontend runs at: http://localhost:3000

---

## 🎛️ Configuration

### Environment Variables

**Backend**
Create `backend/.env`:
```env
MODEL_PATH=facebook/bart-large-cnn
CHUNK_SIZE=1000
```

**Frontend**
No environment variables needed (API URL is hardcoded for simplicity)

---

## 🔄 Usage

### 1. Select Model
- **Auto** – System automatically picks best model based on preference
- **BART** – High-quality summaries, good for long texts
- **T5** – Faster, good for quick summaries

### 2. Set Preference
- **Speed** – Fast summarization, fewer details
- **Quality** – Slower, more accurate summaries
- **Balanced** – Optimized mix of speed and quality

### 3. Input Text or PDF
- Paste text directly into the textarea
- Upload PDF files (supports 50+ pages)

### 4. Process and Download
- Click **"Summarize"** button
- Wait for processing (progress indicator shown)
- View summary in the results card
- Copy or download the summary

---

## 📊 Performance

### Model Comparison
| Model | Speed | Quality | Best For |
|-------|-------|---------|----------|
| **BART** | Medium | High | Important documents, quality focus |
| **T5** | Fast | Medium | Quick summaries, casual reading |
| **Auto** | Varies | Varies | General use |

### Large Document Handling
For PDFs >10,000 characters:
1. Document split into chunks
2. Each chunk summarized in parallel
3. Intermediate summaries aggregated
4. Final summary generated using BART

---

## 📋 API Endpoints

### POST /summarize
Summarizes text or PDF content.

**Request:**
```http
POST /summarize
Content-Type: multipart/form-data

{text: "..." or file: <pdf>}
```

**Response (Success):**
```json
{
  "summary": "The summary text...",
  "model_used": "bart",
  "processing_time": 4.75
}
```

**Response (Error):**
```json
{
  "detail": "Error message"
}
```

---

## 📚 Key Features Explained

### Adaptive Chunking
```python
if len(text) > 10000:
    # Hierarchical summarization for large documents
    chunks = chunk_text(text, chunk_size=1000)
    intermediate = parallel_summarize(chunks)
    final = summarize_with_bart(intermediate)
elif len(text) > 5000:
    # Standard chunking for medium documents
    chunks = chunk_text(text, chunk_size=1500)
    final = parallel_summarize(chunks)
else:
    # Direct summarization for small texts
    final = summarize_with_bart(text)
```

### Smart Model Routing
```python
def select_model(preference):
    if preference == "speed":
        return "t5"
    elif preference == "quality":
        return "bart"
    else:  # balanced
        return "auto"
```

---

## 🚀 Performance

**Average Processing Times:**
- Short text (<500 chars): 2-3 seconds
- Medium text (1000-5000 chars): 4-6 seconds
- Large text (>10000 chars): 8-15 seconds
- 50-page PDF: 15-45 seconds (highly dependent on page complexity)

**Parallel Processing:**
Each chunk is summarized independently using `ThreadPoolExecutor`.
Up to 8 chunks can be processed concurrently (default).

---

## 🐛 Troubleshooting

### Backend Issues
```bash
# Check if server is running
curl http://localhost:8000

# View logs
journalctl -u summarizer -f
```

### Frontend Issues
```bash
# Clear cache
npm run dev -- --no-turbopack

# Check network requests
Open browser dev tools (F12)
```

### Common Problems
- **Models not downloading** – Ensure internet connection during first run
- **Large PDF errors** – Check system RAM (4GB+ recommended)
- **Slow performance** – Close other applications, ensure backend is running

## Usage
1. Paste text OR upload a PDF
2. Select:
Model (Auto / BART / T5)
3. Preference (Speed / Quality / Balanced)
4. Click Summarize
5. View summary + processing time
6. Copy or download output