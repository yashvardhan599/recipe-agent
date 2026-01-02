# 🍝 Multi-Agent Recipe Generator (Italian Chef AI)

A multi-agent AI recipe generator that simulates the workflow of a seasoned Italian chef.  
The system uses a Supervisor Agent to classify user intent and route the conversation through specialized cooking agents for greeting, preference collection, recipe creation, step-by-step cooking, and feedback.

---

## 🚀 Key Features

- Supervisor-based intent classification
- Warm Italian chef personality
- Preference-driven recipe generation
- High-level recipe planning (no premature steps)
- On-demand step-by-step cooking instructions
- Feedback collection after recipe completion
- Strictly limited to cooking-related conversations

---

## 🧠 System Architecture

This project follows a **Supervisor → Specialized Agents** architecture.

### Supervisor Agent
- Classifies user intent
- Chooses the next action
- Never answers user questions directly
- Ensures the conversation stays within cooking

### Specialized Agents
- **Greeting Agent** – Welcomes the user as an Italian chef
- **Preference Agent** – Collects missing cooking preferences
- **Recipe Agent** – Generates a personalized recipe overview
- **Step-by-Step Agent** – Provides numbered cooking instructions
- **Feedback Agent** – Collects user rating and comments

---

## 🔄 Conversation Flow

1. User sends a message
2. Supervisor classifies intent
3. Appropriate agent is invoked
4. Response is returned to the user
5. Supervisor re-evaluates the next step
6. Flow ends when the `FINISH` action is triggered

---

## 🧩 Prompt Design Philosophy

Each agent is controlled by a strict, role-specific prompt:

- Supervisor only classifies intent
- Preference agent only asks for missing details
- Recipe agent generates high-level recipes only
- Step agent provides clear numbered steps
- Feedback agent only collects feedback

This ensures clean separation of responsibilities and predictable behavior.

---

## 📁 Project Structure

```text
agent_graph/
    ├── __init__.py
    ├── agent.py            # Graph entry & orchestration
    ├── llm_model.py        # LLM configuration
    ├── nodes.py            # Supervisor node logic
    ├── prompt.py           # All agent prompts
    ├── runnables.py        # Runnable definitions
    ├── state.py            # Shared graph state
    ├── tools.py            # Agent behaviors
    ├── requirements.txt
    └── streamlit_app.py    # Streamlit UI

---

## 🖥 User Interface

The project includes a simple Streamlit-based chat UI that allows users to:
- Interact naturally with the chef assistant
- Build recipes step-by-step
- Request detailed cooking instructions
- Provide feedback at the end

---

## 📦 Installation & Run

```bash
git clone https://github.com/yashvardhan599/recipe-generator-agent.git
cd recipe-generator-agent
pip install -r requirements.txt
streamlit run streamlit_app.py