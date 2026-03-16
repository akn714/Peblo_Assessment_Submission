from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, List

from app.services.llm_service import get_llm_service, LLMServiceError


def _load_prompt_template() -> str:
    prompt_path = Path(__file__).resolve().parent.parent / "prompts" / "quiz_prompt.txt"
    return prompt_path.read_text(encoding="utf-8")


def generate_questions_from_chunk(chunk_text: str) -> List[Dict[str, Any]]:
    prompt_template = _load_prompt_template()
    prompt = prompt_template.replace("{chunk_text}", chunk_text)

    llm = get_llm_service()
    result = llm.generate_json(prompt)

    questions = result.get("questions")
    if not isinstance(questions, list):
        raise LLMServiceError("LLM did not return a questions list")

    return questions
