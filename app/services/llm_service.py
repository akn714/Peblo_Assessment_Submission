import json
from typing import Any, Dict, Optional

from app.config import settings


class LLMServiceError(Exception):
    pass


class LLMService:
    def __init__(self, api_key: Optional[str] = None, provider: str = "groq"):
        self.provider = provider.lower()
        self.api_key = api_key or settings.llm_api_key

        if self.provider == "openai":
            try:
                import openai

                openai.api_key = self.api_key
                self._client = openai
            except ImportError as exc:
                raise LLMServiceError("OpenAI SDK is required for provider=openai") from exc

    def generate_json(self, prompt: str, max_tokens: int = 1024) -> Dict[str, Any]:
        # groq is treated as a free provider and uses a mock response when we can't reach an API.
        if self.provider in {"groq", "mock"}:
            return self._generate_mock(prompt)

        if self.provider == "openai":
            if not self.api_key:
                return self._generate_mock(prompt)
            return self._generate_openai(prompt, max_tokens=max_tokens)

        raise LLMServiceError(f"Unsupported LLM provider: {self.provider}")

    def _generate_openai(self, prompt: str, max_tokens: int = 1024) -> Dict[str, Any]:
        if not self.api_key:
            raise LLMServiceError("Missing OpenAI API key")

        completion = self._client.ChatCompletion.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "You are an educational quiz generator."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=max_tokens,
            temperature=0.3,
        )

        text = completion.choices[0].message.content
        try:
            return json.loads(text)
        except json.JSONDecodeError as exc:
            raise LLMServiceError(
                "LLM response could not be parsed as JSON. "
                "Make sure the model returns JSON only.\n" + text
            ) from exc

    def _generate_mock(self, prompt: str) -> Dict[str, Any]:
        # A fallback mock response to enable local development without an LLM key.
        return {
            "questions": [
                {
                    "question": "What is the main idea of the passage?",
                    "type": "MCQ",
                    "options": [
                        "The key definition",
                        "A secondary detail",
                        "An unrelated idea",
                        "A numeric fact",
                    ],
                    "answer": "The key definition",
                    "difficulty": "easy",
                },
                {
                    "question": "True or False: The passage discusses the main topic.",
                    "type": "True/False",
                    "options": ["True", "False"],
                    "answer": "True",
                    "difficulty": "medium",
                },
                {
                    "question": "___ is an important concept mentioned in the text.",
                    "type": "Fill in the blank",
                    "options": None,
                    "answer": "An important concept",
                    "difficulty": "hard",
                },
            ]
        }


def get_llm_service() -> LLMService:
    return LLMService(api_key=settings.llm_api_key, provider=settings.llm_provider)
