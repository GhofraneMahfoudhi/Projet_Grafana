# llm/mistral_llm.py

from mistralai.client import MistralClient
from langchain.llms.base import LLM
from typing import List, Optional
from langchain.schema import Generation, LLMResult
from pydantic import Field

class CustomMistralLLM(LLM):
    client: MistralClient = Field(default=None, exclude=True)
    model_name: str = "mistral-large-latest"

    def __init__(self, api_key: str, model_name: str = "mistral-large-latest"):
        super().__init__()
        self.client = MistralClient(api_key=api_key)
        self.model_name = model_name

    @property
    def _llm_type(self) -> str:
        return "custom-mistral"

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        chat_response = self.client.chat(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return chat_response.choices[0].message.content