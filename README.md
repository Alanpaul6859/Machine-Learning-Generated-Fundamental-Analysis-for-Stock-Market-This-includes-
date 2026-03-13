# Machine Learning Generated Fundamental Analysis for Stock Market

## Overview
This project automatically generates **fundamental analysis reports for stock market companies** using financial data and a simple machine learning scoring model.

The system fetches financial metrics of publicly listed companies and generates a structured analysis report that evaluates company performance and provides an automated recommendation such as **Buy, Hold, or Sell**.

This project demonstrates skills in:

- Backend development using **Django**
- Financial data processing using **Python**
- Machine learning modeling with **Scikit‑learn**
- Data analysis with **Pandas & NumPy**
- Stock data extraction using **Yahoo Finance API (yfinance)**

---

# Features

- Fetch real‑time stock financial data
- Process financial metrics automatically
- Apply machine learning model to score companies
- Generate automated fundamental analysis reports
- REST API endpoint for stock analysis
- Easily extendable for dashboards or web apps

---

# Technologies Used

## Programming Language
Python

## Backend Framework
Django

## Machine Learning
Scikit‑learn

## Data Processing
Pandas  
NumPy

## Financial Data API
Yahoo Finance (yfinance)

## Visualization Support (optional)
Matplotlib

---

# Project Structure

ml_fundamental_analysis/

manage.py

requirements.txt

README.md

analysis_project/

settings.py

urls.py

wsgi.py

asgi.py

analysis_app/

views.py

urls.py

financial_data.py

ml_model.py

report_generator.py

data/

sample_financial_data.csv

---

# Installation Guide

## 1 Clone the Repository

git clone https://github.com/yourusername/ml-fundamental-analysis.git

cd ml-fundamental-analysis

---

## 2 Create Virtual Environment (Recommended)

Windows

python -m venv venv

venv\Scripts\activate

Mac / Linux

python3 -m venv venv

source venv/bin/activate

---

## 3 Install Dependencies

pip install -r requirements.txt

---

## 4 Run Database Migration

python manage.py migrate

---

## 5 Run the Django Server

python manage.py runserver

Server will start at:

http://127.0.0.1:8000/

---

# API Usage

Generate stock analysis report:

http://127.0.0.1:8000/api/analyze/?ticker=AAPL

Example:

http://127.0.0.1:8000/api/analyze/?ticker=TSLA

---

# Example Output

{
"Revenue Growth": "Positive",
"Profitability": "High",
"Debt Level": "Low",
"ML Score": 0.82,
"Recommendation": "Strong Buy"
}

---

# How the System Works

Step 1  
User sends stock ticker via API.

Step 2  
System fetches financial data using Yahoo Finance.

Step 3  
Financial metrics are processed.

Step 4  
Machine learning model predicts a company score.

Step 5  
Report generator converts the score into an investment recommendation.

---

# Future Improvements

Add LSTM / Deep Learning stock prediction

Build React dashboard for visualization

Add historical financial dataset training

Deploy system on cloud (AWS / GCP)

Add multi‑company comparison feature

---

# Author

Machine Learning Fundamental Stock Analysis Project

Built for learning purposes and portfolio demonstration.