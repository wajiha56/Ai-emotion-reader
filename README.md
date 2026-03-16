# AI Emotion Reader

🟢 **LIVE DEMO:**  
https://ai-emotion-reader-g98ygd7aip4amfbvcajryi.streamlit.app/

---

## Project Overview

AI Emotion Reader is a simple web-based Natural Language Processing (NLP) application that analyzes the emotional sentiment of text entered by a user.

The application uses **Python**, **TextBlob**, and **Streamlit** to process user input and classify it as **Positive**, **Negative**, or **Neutral** sentiment.

The app is deployed publicly using **Streamlit Community Cloud**, allowing anyone to access and test the AI system directly from a web browser.

---

## Features

- Real-time sentiment analysis
- User-friendly web interface
- Instant emotion classification
- Cloud deployment for global access
- Lightweight and fast execution

---

## Live Application

You can test the application here:

https://ai-emotion-reader-g98ygd7aip4amfbvcajryi.streamlit.app/

---

## Technology Stack

| Technology | Purpose |
|-----------|--------|
| Python | Core programming language |
| Streamlit | Web application framework |
| TextBlob | Natural Language Processing |
| GitHub | Version control and project hosting |
| Streamlit Cloud | Application deployment |

---

## Project Structure
AI-emotion-reader
│
├── app.py
├── requirements.txt
└── README.md


---

## Installation (Local Setup)

If you want to run the project locally, follow these steps.

### 1. Clone the repository

```bash
git clone https://github.com/wajiha56/AI-emotion-reader.git
2. Navigate to the project folder
cd AI-emotion-reader
3. Install dependencies
pip install -r requirements.txt
4. Run the application
streamlit run app.py
How the Model Works

The application uses TextBlob sentiment polarity scoring.

Polarity range: -1 to +1

Score	Sentiment
> 0	Positive
< 0	Negative
= 0	Neutral

The text entered by the user is analyzed and classified based on this polarity score.

Use Cases

Customer feedback analysis

Social media sentiment monitoring

Product review evaluation

NLP learning projects

AI portfolio demonstration

Deployment

The application is deployed using Streamlit Community Cloud.

Deployment workflow:

Local Development
       ↓
GitHub Repository
       ↓
Streamlit Cloud Deployment
       ↓
Live Web Application
Author

Wajiha Arshad
Data Science Graduate

Skills:

Python

Data Analysis

Machine Learning

Streamlit App Development

Data Visualization
