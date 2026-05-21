# BA Requirement Studio

A premium light-theme Streamlit application that helps a junior Business Analyst analyze requirements with Senior BA-style guidance.

## Pages

1. **Dashboard**  
   Explains the application, use cases, workflow, and key outputs.

2. **Requirement Analysis**  
   Paste raw stakeholder requirements and generate structured BA analysis.

3. **Report Generation**  
   Review the final stakeholder-ready report and download it as Markdown.

## Features

- Premium light SaaS-style UI
- Three-page Streamlit navigation
- Senior BA mentoring workflow
- Requirement intake analysis
- Clarifying questions
- Functional requirements
- User stories
- Acceptance criteria
- Risks and dependencies
- Final BRD-style report
- Polymorphism-based reusable UI components
- LangChain-based workflow

## Setup

```bash
cd ba_requirement_analyzer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your API key inside `.env`:

```bash
GROQ_API_KEY=your_key_here
```

Run:

```bash
streamlit run app.py
```

## Folder Structure

```text
ba_requirement_analyzer/
├── app.py
├── requirements.txt
├── .env.example
├── README.md
├── assets/
│   └── styles.css
└── src/
    ├── __init__.py
    ├── config.py
    ├── llm.py
    ├── prompts.py
    ├── models.py
    ├── workflow.py
    └── ui_components.py
```
