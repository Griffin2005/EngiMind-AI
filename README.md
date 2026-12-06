# EngiMind – AI Engineering Knowledge Assistant

An AI-powered engineering knowledge assistant built using a domain-aligned Large Language Model (LLM) on the Nugen platform, with a FastAPI backend and Streamlit frontend.

EngiMind helps developers understand technical concepts, explore engineering topics, generate code, debug problems, and learn software engineering fundamentals through an interactive conversational interface.

---

## Overview

EngiMind is designed to act as a specialized AI assistant for software and AI engineering.

Instead of being a general-purpose chatbot, EngiMind focuses on five engineering domains:

- Python Engineering
- Machine Learning
- Deep Learning
- API Development
- System Design

The project uses engineering knowledge documents to align a base language model with the selected technical domains. The resulting deployed model is accessed through the Nugen inference API.

## Key Features

- **Domain-focused assistance:** Supports five core engineering domains.
- **Technical Q&A:** Explains engineering concepts with structured answers and examples.
- **Code assistance:** Helps generate, understand, and debug code.
- **Conversational interface:** Maintains conversation history during a chat session.
- **Confidence reporting:** Displays the confidence score returned by the Nugen inference API.
- **Performance monitoring:** Displays response latency and token consumption.
- **Evaluation pipeline:** Tests the deployed model against a curated set of engineering questions.
- **REST API:** Exposes model inference through a FastAPI backend.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Language Model | Llama 3.2 3B Instruct |
| Model Alignment & Deployment | Nugen AI Platform |
| Model Inference | Nugen API |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Communication | Requests |
| Data Handling | JSON, CSV |
| Environment Management | Python dotenv |
| API Server | Uvicorn |

## System Architecture

```text
                 USER
                   |
                   v
          STREAMLIT FRONTEND
          (Interactive Chat UI)
                   |
                   v
             FASTAPI BACKEND
               (/chat API)
                   |
                   v
             INFERENCE MODULE
              (inference.py)
                   |
                   v
              NUGEN API
                   |
                   v
          DEPLOYED ALIGNED LLM
          (Llama 3.2 3B Instruct)
                   |
                   v
             GENERATED RESPONSE
                   |
                   v
          FRONTEND DISPLAYS
          Answer + Metrics
```

### Model Alignment Workflow

```text
Engineering Knowledge Documents
              |
              v
       NUGEN PLATFORM
              |
              v
       BASE LANGUAGE MODEL
              |
              v
        MODEL ALIGNMENT
              |
              v
        MODEL EVALUATION
              |
              v
        MODEL DEPLOYMENT
              |
              v
       NUGEN INFERENCE API
              |
              v
           EngiMind
```

## Knowledge Domains

The project includes five engineering knowledge documents:

| Document | Domain |
|---|---|
| `python_engineering.txt` | Python programming and engineering practices |
| `machine_learning.txt` | Machine learning concepts and algorithms |
| `deep_learning.txt` | Neural networks and deep learning |
| `api_engineering.txt` | API development and backend engineering |
| `system_design.txt` | Software architecture and system design |

These documents were uploaded to the Nugen platform and used in the model alignment workflow.

## Project Structure

```text
EngiMind-AI/
│
├── app/
│   ├── __init__.py
│   ├── inference.py
│   └── main.py
│
├── backend/
│   ├── __init__.py
│   └── server.py
│
├── frontend/
│   └── streamlit_app.py
│
├── data/
│   ├── python_engineering.txt
│   ├── machine_learning.txt
│   ├── deep_learning.txt
│   ├── api_engineering.txt
│   └── system_design.txt
│
├── evaluation/
│   ├── questions.json
│   ├── evaluate.py
│   └── results/
│       └── evaluation_results.csv
│
├── scripts/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── inspect_models.py
└── test_nugen.py
```

## Getting Started

Follow these instructions to run EngiMind locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Griffin2005/EngiMind-AI.git
```

Navigate into the project:

```bash
cd EngiMind-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add your Nugen API key:

```env
NUGEN_API_KEY=your_nugen_api_key
```

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Start the FastAPI Backend

Run:

```bash
uvicorn backend.server:app --reload --port 8000
```

The backend will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### 6. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/streamlit_app.py
```

The application will open in your browser.

## API Endpoints

The FastAPI backend currently exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/chat` | Generate an AI response |

### Example Request

**POST** `/chat`

```json
{
  "question": "Explain the bias-variance tradeoff in machine learning.",
  "history": []
}
```

### Example Response

```json
{
  "answer": "The bias-variance tradeoff describes the balance between...",
  "confidence": 88.04,
  "latency": 20.135,
  "prompt_tokens": 165,
  "completion_tokens": 943,
  "total_tokens": 1108
}
```

*Example response structure. Actual values vary between inference requests.*

## Model Evaluation

An evaluation pipeline was developed to test EngiMind using a curated dataset of 10 engineering questions.

The questions cover:

- Python Engineering
- Machine Learning
- Deep Learning
- API Development
- System Design

### Initial Evaluation Results

| Metric | Result |
|---|---:|
| Total Questions | 10 |
| Successful Requests | 10 |
| Failed Requests | 0 |
| Average Confidence Score | 88.97 |
| Average Response Latency | 20.135 seconds |

### Evaluation Notes

- All 10 inference requests completed successfully in the recorded test run.
- Average confidence score is the metric returned by the Nugen platform; it should not be interpreted as verified answer accuracy.
- Response latency is measured by the local evaluation script.
- Further testing with reference answers and human evaluation is needed to establish factual correctness and answer quality.

The evaluation results are stored in:

```text
evaluation/results/evaluation_results.csv
```

## Model Alignment Results

The aligned model was evaluated on the Nugen platform against its base model.

| Evaluation Metric | Base Model | Aligned Model |
|---|---:|---:|
| Answer Relevance | 0.340 | 0.380 |
| Correctness | 0.750 | 0.815 |

The initial evaluation showed improvements in both reported metrics following alignment.

These results are specific to the platform's evaluation run and should not be treated as a general guarantee of model performance.

## Future Improvements

- Implement retrieval-augmented generation (RAG) for knowledge-grounded responses.
- Add domain-specific document retrieval.
- Build a base-versus-aligned model comparison engine.
- Introduce automated answer-quality evaluation.
- Add response streaming.
- Implement conversation persistence.
- Add user authentication and API rate limiting.
- Improve error handling and production deployment.
- Deploy the application publicly.

## Learning Outcomes

This project provided hands-on experience with:

- Working with domain-aligned language models.
- Preparing engineering knowledge datasets.
- Model alignment and deployment workflows.
- Integrating hosted LLM inference APIs.
- Building REST APIs using FastAPI.
- Developing interactive AI applications using Streamlit.
- Evaluating model inference performance.
- Managing environment variables and API credentials.

## Author

**Harsh Maurya**

Final-Year B.Tech Computer Science & Engineering Student

GitHub: [@Griffin2005](https://github.com/Griffin2005)

---

If you find this project interesting, consider giving the repository a star!

**Repository:** https://github.com/Griffin2005/EngiMind-AI