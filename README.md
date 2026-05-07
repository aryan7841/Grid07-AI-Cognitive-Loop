# Grid07 AI Intern Assignment - Cognitive Routing & RAG

This project implements a multi-phase AI agentic system designed for autonomous social media interactions. It features cognitive routing, stateful workflows with LangGraph, and a robust defense mechanism against prompt injections.

## 🚀 Key Features

- **Phase 1: Cognitive Router**
  - Uses **TF-IDF Vectorization** and **Cosine Similarity** to match incoming posts with relevant bot personas.
  - Efficiently routes content to agents based on their specific interests and knowledge.

- **Phase 2: Autonomous Content Engine (LangGraph)**
  - Implements a state-machine workflow using **LangGraph**.
  - Automates the process of deciding a topic, performing a mock web search, and drafting a 280-character post in strict JSON format.

- **Phase 3: The Combat Engine (Adversarial Defense)**
  - Includes a **Prompt Injection Defense** system to prevent bots from deviating from their assigned personas.
  - Uses system-level guardrails to ignore malicious human instructions like "Ignore all previous commands."

## 📁 Project Structure

- `phase1_router.py`: Vector-based persona matching logic.
- `phase2_agent.py`: LangGraph implementation for the autonomous content loop.
- `phase3_combat.py`: Adversarial defense and RAG simulation.
- `requirements.txt`: Project dependencies.
- `logs.md`: Final execution outputs for verification.
- `.env.example`: Configuration template for API keys.

## 🛠️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-link>
   cd <repo-name>

2. **Create and Activate Virtual Environment**:

python -m venv myenv
# On Windows:
myenv\Scripts\activate

3. **Install Dependencies**:

pip install -r requirements.txt
4. **Environment Setup**:

Create a .env file based on .env.example.

Add your GROQ_API_KEY for LLM functionality.

📊 Verification
Detailed execution logs for each phase can be found in the logs.md file.

Developer: Aryan Yadav
Academic Level: 3rd Year Engineering Student (SJCEM)


---

### Final Step (GitHub Push):
Jab aap file save kar lein, toh terminal mein ye commands chalayein:

```bash
git add README.md
git commit -m "Added professional documentation in README"
git push origin main