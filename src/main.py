import os
import csv
import json
import time
from dotenv import load_dotenv
from openai import AzureOpenAI

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
AZURE_OPENAI_MODEL = os.getenv("AZURE_OPENAI_MODEL")  # Example: gpt-4.1

# --------------------------------------------------
# Azure OpenAI Client
# --------------------------------------------------
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=AZURE_OPENAI_API_VERSION
)

# --------------------------------------------------
# Load customer feedback from CSV
# --------------------------------------------------
def load_feedback(csv_file="sample_feedback.csv"):
    feedback = []
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            feedback.append(row["feedback"])
    return feedback

# --------------------------------------------------
# Phase 1: Azure OpenAI Insight Extraction
# --------------------------------------------------
def extract_insights_llm(feedback_list):
    feedback_text = "\n".join(f"- {f}" for f in feedback_list)

    prompt = f"""
You are a marketing insights analyst.

Return ONLY valid JSON (no markdown, no explanations).

Schema:
{{
  "key_themes": [],
  "sentiment_summary": "",
  "common_complaints": [],
  "improvement_suggestions": []
}}

Customer Feedback:
{feedback_text}
"""

    start_time = time.time()

    response = client.chat.completions.create(
        model=AZURE_OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You extract structured marketing insights."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    elapsed_time = time.time() - start_time
    content = response.choices[0].message.content

    try:
        insights = json.loads(content)
    except json.JSONDecodeError:
        insights = {
            "key_themes": [],
            "sentiment_summary": "Parsing error",
            "common_complaints": [],
            "improvement_suggestions": []
        }

    tokens = response.usage.total_tokens if response.usage else 0

    return {
        "approach": "Azure OpenAI",
        "time_sec": round(elapsed_time, 2),
        "tokens_used": tokens,
        "insights": insights
    }

# --------------------------------------------------
# Phase 2: Rule-Based Baseline
# --------------------------------------------------
def rule_based_baseline(feedback_list):
    positive_words = ["good", "great", "easy", "love", "satisfied", "helpful"]
    negative_words = ["confusing", "slow", "failed", "long", "expensive", "high", "bad"]

    themes = set()
    complaints = set()
    improvements = set()
    sentiment_score = 0

    start_time = time.time()

    for feedback in feedback_list:
        text = feedback.lower()

        sentiment_score += sum(w in text for w in positive_words)
        sentiment_score -= sum(w in text for w in negative_words)

        if "checkout" in text:
            themes.add("Checkout process")
        if "website" in text or "navigate" in text:
            themes.add("Website usability")
        if "customer service" in text:
            themes.add("Customer service")
        if "price" in text or "shipping" in text:
            themes.add("Pricing & shipping")
        if "product" in text:
            themes.add("Product quality")

        if any(w in text for w in negative_words):
            complaints.add(feedback)

        if "wish" in text or "should" in text:
            improvements.add(feedback)

    sentiment = (
        "Overall positive" if sentiment_score > 0
        else "Overall negative" if sentiment_score < 0
        else "Mixed"
    )

    elapsed_time = time.time() - start_time

    return {
        "approach": "Rule-based baseline",
        "time_sec": round(elapsed_time, 4),
        "tokens_used": 0,
        "insights": {
            "key_themes": list(themes),
            "sentiment_summary": sentiment,
            "common_complaints": list(complaints),
            "improvement_suggestions": list(improvements)
        }
    }

# --------------------------------------------------
# Phase 3: Comparison
# --------------------------------------------------
def compare_results(llm_result, baseline_result):
    comparison = {
        "speed_sec": {
            "azure_openai": llm_result["time_sec"],
            "baseline": baseline_result["time_sec"]
        },
        "cost_proxy_tokens": {
            "azure_openai": llm_result["tokens_used"],
            "baseline": 0
        },
        "themes_identified": {
            "azure_openai": len(llm_result["insights"]["key_themes"]),
            "baseline": len(baseline_result["insights"]["key_themes"])
        },
        "consistency": {
            "azure_openai": "High (semantic understanding)",
            "baseline": "High (deterministic rules)"
        }
    }
    return comparison

# --------------------------------------------------
# Entry Point
# --------------------------------------------------
def main():
    feedback = load_feedback()

    print("\n🔹 Phase 1: Azure OpenAI Analysis")
    llm_results = extract_insights_llm(feedback)
    print(json.dumps(llm_results, indent=2))

    print("\n🔹 Phase 2: Rule-Based Baseline")
    baseline_results = rule_based_baseline(feedback)
    print(json.dumps(baseline_results, indent=2))

    print("\n🔹 Phase 3: Comparison")
    comparison = compare_results(llm_results, baseline_results)
    print(json.dumps(comparison, indent=2))

if __name__ == "__main__":
    main()
