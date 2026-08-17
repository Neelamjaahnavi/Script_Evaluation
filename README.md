# Student Script Verifier & AI Answer Evaluator

An AI-driven portal that enables teachers to publish script/answer prompts and automatically evaluates student submissions using the Gemini API. The system grades responses based on semantic similarity and conceptual overlap against the reference answer while providing separate dashboards for Teachers and Students.

## Features

- **Dual-Role Interface:**
  - **Student Portal:** View questions, submit written scripts/answers, and instantly receive AI evaluation reports.
  - **Teacher Portal:** Create evaluation prompts, set reference answers, view class rankings, and add manual reviews.
- **Semantic Evaluation:** Uses Gemini 2.5 Flash to grade answers contextually rather than relying on strict keyword matching.
- **Automated Feedback & Scores:** Calculates scores out of maximum allocated marks alongside percentage similarity and suggestions.

## Directory Structure

```text
Script_Evaluation/
├── app.py                  # Main Dual-Dashboard Application (Streamlit)
├── evaluator.py            # Gemini API Integration & Scoring Logic
├── database.py             # SQLite Database Manager
├── .gitignore              # Git Ignore Rules
├── README.md               # Project Documentation
└── requirements.txt        # Python Dependencies
```
## Getting Started
## Prerequisites

- Python 3.10 or higher installed.
- A Gemini API Key from Google AI Studio.

## Installation
Clone the repository:

```text
git clone [https://github.com/Neelamjaahnavi/Script_Evaluation.git](https://github.com/Neelamjaahnavi/Script_Evaluation.git)
cd Script_Evaluation
```

Install dependencies:
```text
pip install -r requirements.txt
```

Configure Environment:
Set your API key in your terminal or environment:

```text
export GEMINI_API_KEY="your-api-key-here"
```

Running the Application
Launch the web app locally:
```text
Bash
streamlit run app.py
```

License
Distributed under the MIT License.
