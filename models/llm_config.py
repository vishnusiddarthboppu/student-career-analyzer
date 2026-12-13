from langchain_groq import ChatGroq
from config.settings import GROQ_API_KEY, MODEL_NAME


def get_llm(temperature=0.3):
    """Create and return the Groq chat model."""
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing! Please check your .env file.")

    llm = ChatGroq(
        model=MODEL_NAME,
        api_key=GROQ_API_KEY,
        temperature=temperature,
    )
    return llm


if __name__ == "__main__":
    try:
        llm = get_llm()
        response = llm.invoke("Say hello in one short sentence.")
        print("Groq connected successfully!")
        print("Response:", response.text)
    except Exception as e:
        print("Error:", e)