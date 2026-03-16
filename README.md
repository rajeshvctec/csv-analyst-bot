# CSV/Excel Data Analyst Bot

An AI-powered data analyst that answers questions about your spreadsheet data in plain English — no SQL or formulas needed.

## Demo
Upload any CSV or Excel file and ask questions like:
- "What is the total revenue by region?"
- "Which product had the highest sales?"
- "Which month had the best performance?"

## Tech Stack
- **LLM:** OpenAI GPT-4o-mini
- **Agent:** LangChain Pandas Agent
- **Data:** Pandas
- **Charts:** Plotly
- **Frontend:** Streamlit
- **Language:** Python 3.9+

## Features
- Upload CSV or Excel files via UI
- Auto-generated charts on load
- Plain English data queries
- Powered by LangChain Pandas Agent
- Works with any tabular dataset

## Setup

1. Clone the repo
```bash
git clone https://github.com/rajeshvctec/csv-analyst-bot.git
cd csv-analyst-bot
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Add your OpenAI API key
```bash
echo "OPENAI_API_KEY=your-key-here" > .env
```

4. Launch the app
```bash
streamlit run app.py
```

5. Upload your CSV or Excel file and start asking questions

## Use Cases
- Sales data analysis
- Healthcare metrics reporting
- Financial data Q&A
- Operations performance tracking
- Any business spreadsheet analysis

## Author
Built by Rajesh Valluri — AI Engineer & Python Developer
