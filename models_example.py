# Template only. Use your own models.py; it just has to expose `model`.
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


class LLM:
    def __init__(self):
        self.model = ChatOpenAI(
            model=os.environ["LLM_MODEL"],
            api_key=os.environ["LLM_API_KEY"],
            base_url=os.getenv("LLM_BASE_URL") or None,  # for OpenAI-compatible providers
        )


model = LLM().model
