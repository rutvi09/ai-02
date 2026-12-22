# ai-02
# AI StudyBuddy — Day 02

A beginner-friendly LLM experiment built with **Python, LangChain, and Groq** as part of the **14 Days of AI Agents Challenge**.

This project explores how Large Language Models (LLMs) respond to different instructions, personalities, and temperature settings.

## Project Overview

AI StudyBuddy experiments with different AI response styles by asking the same question using multiple system messages.

The project compares:
- A Patient Teacher
- A Strict Examiner
- A Friendly Cricket Explainer

It also tests how temperature settings (`0` and `1`) influence the AI's responses.

## Learning Objectives

- Understand what a Large Language Model (LLM) is.
- Make my first LLM API call using Python.
- Learn how system messages influence AI responses.
- Experiment with different temperature values.
- Use LangChain to interact with a Groq-hosted model.
- Manage API keys securely using environment variables.

## Tech Stack

- Python
- LangChain
- LangChain-Groq
- Groq API
- python-dotenv

## Project Structure

```text
ai-studybuddy/
│
├── daily/
│   └── day02.md
│
├── studybuddy/
│   └── llm.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rutvi09/ai-02.git
cd ai-02
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Your API Key

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your real `.env` file or share your API key publicly.

### 6. Run the Project

```bash
python main.py
```

## Experiments

### Experiment 1: System Message

The same question is asked using three different AI personalities.

| AI Style | Expected Behavior |
|---|---|
| Patient Teacher | Simple, step-by-step explanation |
| Strict Examiner | Concise and factual response |
| Friendly Cricket Explainer | Uses cricket analogies while keeping facts accurate |

### Experiment 2: Temperature

| Temperature | Observation |
|---|---|
| 0 | More focused and predictable responses |
| 1 | More varied and creative responses |

**Question Used:** Explain how photosynthesis works.

## Key Learnings

- System messages can guide the tone and style of AI responses.
- Temperature affects the randomness of generated responses.
- LangChain makes it easier to interact with language models.
- API keys should be stored securely using environment variables.

## Daily Challenge

This project is part of the 14 Days of AI Agents Challenge.

My Day 02 documentation is available in [`daily/day02.md`](daily/day02.md).

## Author

**Rutvi Solanki**

GitHub: [@rutvi09](https://github.com/rutvi09)

---

Learning AI one day at a time.
