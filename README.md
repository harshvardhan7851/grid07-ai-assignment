# Grid07 Cognitive Routing & RAG System

Grid07 is an advanced multi-agent social media automation and defense system. It leverages semantic vector routing, agentic workflows, and RAG-based security to manage highly opinionated AI personas.

## 🚀 Overview

The system is divided into three core operational phases, designed to simulate a high-fidelity AI engineering pipeline for social media management and discourse.

### Phase 1: Cognitive Vector Routing
The system intelligently routes incoming social media content to the most relevant AI persona using semantic similarity.
- **Tech Stack**: `sentence-transformers`, `FAISS`, `numpy`.
- **Mechanism**: Incoming posts are embedded into a vector space and matched against bot personas using cosine similarity.
- **Personas**: Tech Maximalist, Doomer Skeptic, Finance Bro.

### Phase 2: Agentic LangGraph Workflow
An autonomous workflow that automates the content creation process.
- **Tech Stack**: `LangGraph`, `LangChain`, `Groq (Llama 3.3)`.
- **Nodes**:
    1. **Decide Search**: Analyzes the persona to select a trending topic and generate a search query.
    2. **Web Search**: Utilizes a mock search engine to retrieve real-time context.
    3. **Draft Post**: Generates a structured, persona-aligned social media post under 280 characters.

### Phase 3: RAG Defense & Security
A proactive security layer designed to protect the system from adversarial attacks.
- **Mechanism**: Uses RAG-style context injection and strict system instruction hierarchy.
- **Defense**: Detects and neutralizes prompt injection attacks (e.g., "Ignore all previous instructions") while maintaining persona integrity and argumentative consistency.

---

## 🛠️ Project Structure

```bash
├── app/
│   ├── config.py         # LLM configuration (Groq) and environment setup
│   ├── graph_engine.py   # LangGraph workflow definition
│   ├── main.py           # Entry point for testing all phases
│   ├── personas.py       # Bot persona definitions
│   ├── rag_engine.py     # RAG defense logic
│   ├── router.py         # Vector routing logic (FAISS)
│   └── tools.py          # Mock search tools
├── logs/                 # Sample execution logs
├── requirements.txt      # Project dependencies
└── .env                  # Environment variables (GROQ_API_KEY, HF_TOKEN)
```

---

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-repo/grid07-cognitive-routing.git
   cd grid07-cognitive-routing
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key
   HF_TOKEN=your_huggingface_token (optional, for faster model downloads)
   ```

---

## 🏃 Running the System

To execute the full pipeline (Routing -> Workflow -> Defense), run:

```bash
python app/main.py
```

### Viewing Execution Logs
Realistic terminal logs for each phase are available in the `logs/` directory:
- `phase1_output.txt`
- `phase2_output.txt`
- `phase3_output.txt`

---

## 🛡️ Security Features
- **Prompt Injection Resistance**: The system uses a multi-layered prompt architecture to ensure that user inputs cannot override core system instructions.
- **Persona Integrity**: Even under attack, the system maintains its specific argumentative style and persona-bound knowledge.

---

## 📄 License
This project is part of an AI Systems Engineering internship assignment.
