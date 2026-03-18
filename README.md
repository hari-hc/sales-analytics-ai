#  Sales Analytics AI

An AI-powered data analysis web application that allows users to upload sales datasets, generate insights, visualize trends, and ask natural language questions.

##  Features

*  Upload CSV datasets
*  Automatic KPI generation
*  Dynamic chart visualization
*  AI-powered insights (local LLM using Ollama)
*  Ask questions in natural language
*  Fallback system for stable results
*  Export PDF reports with charts

##  Tech Stack

* Python
* Streamlit
* Pandas
* Matplotlib
* Ollama (Llama3)
* ReportLab

##  Workflow

1. Upload dataset
2. View preview
3. Get KPIs & charts
4. Generate AI insights
5. Ask questions
6. Export report

##  Important Note

AI features work **only in local environment** using Ollama.

To run AI:

bash:
ollama run llama3

## Installation

bash:
git clone https://github.com/YOUR_USERNAME/sales-ai.git
cd sales-ai

python -m venv venv
venv\Scripts\activate   # Windows

pip install -r requirements.txt
streamlit run app.py



##  Project Highlights

* Hybrid AI + rule-based system
* Automatic column detection
* Dynamic visualization engine
* Error-handling fallback system

##  Author

Hari Charan
