# GeminiLLMApp

A simple and interactive chatbot application built using the Google Gemini LLM API.

## Overview

GeminiLLMApp is a lightweight web-based chatbot that leverages the power of Google's Gemini LLM models. It enables users to interact with an AI-driven assistant through prompts and receive dynamic responses in real-time.

---

## Features

- Prompt-based conversation with Gemini LLM
- Supports multi inputs (text, optional images)
- Simple, clean frontend (e.g., built with Streamlit)
- Easily extendable and customizable

## Prerequisites

- Python 3.9+
- A valid **Gemini API Key** (available from Google AI Studio or Google Developer Console)
- Recommended: virtual environment (venv, conda, etc.)

## Setup & Installation

# Clone the repo

```
git clone https://github.com/18Prashanth/GeminiLLMApp.git
cd GeminiLLMApp

```

# (Optional) Create a virtual environment

```
python3 -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate

```

# Install required dependencies

```
pip install -r requirements.txt

```

Usage

```
# Run the app (modify based on your framework)
streamlit run app.py
# or
python app.py
```

Place your Gemini API key in a .env file or set as environment variable.

Example .env:

```
GOOGLE_API_KEY="your_api_key_here"
```

Open your browser at http://localhost:8501/ (for Streamlit) or the designated port.

## 💡 Author

Prashanth Gowda A S

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Profile-blue?logo=linkedin)](https://www.linkedin.com/in/prashanthgowdaas/)
