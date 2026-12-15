# AI Data Analyst – Business Intelligence & Inventory Forecasting

A Python-based AI Data Analyst application built with Streamlit, Pandas, and Ollama. It analyzes sales and inventory datasets, generates business reports, and provides AI-powered insights and inventory demand forecasts.

## Features

- Upload and analyze CSV datasets.
- Sales revenue analysis.
- Inventory stock analysis and classification.
- Stock alerts for critical and low-stock products.
- Inventory valuation and business recommendations.
- Downloadable TXT and Excel business reports.
- AI-powered data analysis using a locally running Ollama model.
- Inventory demand forecasting.
- Smart reorder recommendations.
- Downloadable inventory forecast CSV.

## Technologies Used

- Python
- Streamlit
- Pandas
- OpenPyXL
- Ollama
- Qwen 2.5
- Requests

## Project Structure

```text
ai-data-analyst/
├── app.py
├── ai_helper.py
├── analyzer.py
├── forecasting.py
├── report_generator.py
├── excel_report.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    ├── sales.csv
    └── products-1000.csv
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-data-analyst
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from https://ollama.com/

Download the Qwen model:

```bash
ollama pull qwen2.5:latest
```

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit, usually:

http://localhost:8501

## Sample Datasets

The project includes sample sales and inventory CSV files for demonstration and testing.

## Forecasting Note

The inventory forecasting module is an educational demonstration. Its current calculations use a small sample sales dataset and simplified demand variability assumptions. Forecasts and reorder recommendations should not be used for real purchasing decisions without proper historical data and validation.

## Author

Developed as a practical Python, Data Analytics, and Local LLM engineering project.
