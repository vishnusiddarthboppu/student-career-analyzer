import os
import streamlit as st
from dotenv import load_dotenv

# Load variables from .env (used locally in VS Code)
load_dotenv()


def get_secret(key, default=None):
    """Read a secret from .env first, or fall back to Streamlit Cloud Secrets."""
    value = os.getenv(key)
    if value:
        return value
    try:
        return st.secrets[key]
    except Exception:
        return default


GROQ_API_KEY = get_secret("GROQ_API_KEY")
MODEL_NAME = get_secret("GROQ_MODEL_NAME", "openai/gpt-oss-120b")

CAREER_DOMAINS = [
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Generative AI Engineer",
    "Python Developer",
    "Business Intelligence Analyst",
    "Data Engineer",
]