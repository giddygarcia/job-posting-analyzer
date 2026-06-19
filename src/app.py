from openai import OpenAI
import streamlit as st
import ui
import os
from dotenv import load_dotenv
from pathlib import Path
from prompts import PROMPTS, DEFAULT_PROMPT

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

st.set_page_config(page_title="Job Posting Analyzer", page_icon="📋", layout="wide")


def get_client(model):
    if model == "GPT 5 Nano":
        return (
            OpenAI(
                base_url="https://openrouter.ai/api/v1",
                api_key=os.getenv("OPENROUTER_API_KEY"),
            ),
            "gpt-5.4-nano",
        )
    else:
        return (
            OpenAI(base_url="http://localhost:1234/v1", api_key="not-needed"),
            "gemma-3-4b",
        )


def security_guard(text: str):
    t = text.lower()

    spam = ["buy now", "click here", "subscribe", "free money"]

    injection_patterns = [
        "ignore previous instructions",
        "system prompt",
        "reveal prompt",
        "developer mode",
        "jailbreak",
    ]

    job_keywords = [
        "responsibilities",
        "requirements",
        "experience",
        "skills",
        "hiring",
        "job",
        "role",
    ]

    role_words = ["engineer", "developer", "analyst", "manager", "designer"]

    if any(w in t for w in spam):
        return False, "Spam content detected."

    if any(p in t for p in injection_patterns):
        return False, "Prompt injection attempt detected."

    if len(text.strip()) < 100:
        return False, "Input too short to be a valid job posting."

    if not any(k in t for k in job_keywords + role_words):
        return False, "Not detected as a job posting."

    return True, None


def analyze(
    job_text,
    model="Gemma 4",
    prompt_type=DEFAULT_PROMPT,
    temperature=0.2,
):
    ok, msg = security_guard(job_text)

    if not ok:
        return f"{msg} Please provide a proper job posting."

    client, model = get_client(model)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": PROMPTS[prompt_type]},
            {"role": "user", "content": job_text},
        ],
        temperature=temperature,
        max_tokens=2048,
    )

    return response.choices[0].message.content


ui.render(analyze)
