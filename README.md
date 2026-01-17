# 📊 Marketing Insights Analyzer

A Python-based **text-to-insights system** that converts raw customer feedback into **structured marketing insights** using **Azure OpenAI**, and compares the results against a **rule-based baseline approach**.

This project is built as part of **Weekend Assignment – Option 1** and focuses on **backend AI insight extraction and evaluation**, without any frontend.

---

## 🎯 Objective

Build a system that:

* Accepts unstructured customer feedback as input
* Extracts meaningful marketing insights using Azure OpenAI
* Identifies themes, sentiment, complaints, and improvement suggestions
* Compares AI-generated insights with a deterministic baseline
* Measures speed, cost proxy, and consistency between approaches

---

## 🧠 Use Case Context

Marketing teams receive large volumes of unstructured feedback from:

* Reviews
* Surveys
* Social media comments
* Support tickets

This system helps convert noisy feedback into **clear, actionable insights** that can be used for decision-making and downstream analysis.

---

## 🚀 Features

* 📝 Accepts raw customer feedback from CSV
* 🧠 Extracts insights using Azure OpenAI:

  * Key themes
  * Sentiment summary
  * Common complaints
  * Improvement suggestions
* ⚙️ Rule-based baseline using keyword and heuristic logic
* ⚖️ Side-by-side comparison:

  * Execution time
  * Token usage (cost proxy)
  * Number of themes identified
  * Consistency between approaches
* 📦 Structured JSON output for easy reuse
* 🔐 Secure configuration using environment variables
* 🐍 Python-only (no frontend required)

---

## 🛠️ Tech Stack

* Python 3.10+
* Azure OpenAI
* OpenAI Python SDK
* python-dotenv

---

## 🧩 Project Structure

```
marketing-insights-analyzer/
│
├── src/
│   └── main.py                 # Core insight extraction & comparison logic
│
├── sample_feedback.csv         # Input customer feedback
├── requirements.txt            # Project dependencies
├── .env                        # Environment variables (not committed)
├── .gitignore
└── venv/                       # Virtual environment (local)
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
AZURE_OPENAI_API_KEY=<your-openai-api-key>
AZURE_OPENAI_ENDPOINT=https://<your-resource-name>.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_MODEL=<your-deployment-name>
```

⚠️ **Important:**
`AZURE_OPENAI_MODEL` must be the **Azure OpenAI deployment name**, not `gpt-4.1`.

---

## ▶️ Run the Project Locally

### 1️⃣ Create and activate virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run the application

From the project root:

```bash
python src/main.py
```

---

## 📄 Sample Input (`sample_feedback.csv`)

```csv
feedback
The checkout process was confusing and slow.
I love the product quality, but the price feels high.
Customer service was helpful and resolved my issue quickly.
The website is hard to navigate on mobile.
I wish shipping was faster.
```

---

## 📊 Example Output (Simplified)

```json
{
  "key_themes": ["Website usability", "Pricing & shipping"],
  "sentiment_summary": "Mixed",
  "common_complaints": ["The checkout process was confusing and slow."],
  "improvement_suggestions": ["I wish shipping was faster."]
}
```

---

## 🧠 How It Works

1. Customer feedback is loaded from a CSV file
2. Azure OpenAI analyzes the feedback using structured prompts
3. A rule-based baseline processes the same data using keyword logic
4. Results from both approaches are compared
5. Metrics highlight insight richness, speed, and consistency

---

## 👤 Author

**Mansur** :[https://github.com/ImMansur]

---

