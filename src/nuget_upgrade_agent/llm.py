import os
import random
import time

from google import genai
from google.genai import errors, types
from pydantic import BaseModel

PRICES_LIST = {
    "gemini-3.5-flash-lite": {"input_tokens": 0.30, "output_tokens": 2.50},
}
RETRYABLE_CODES = {429, 500, 503, 504}

class LLMResponse(BaseModel):
    response_message: str
    model_name: str
    input_tokens: int
    output_tokens: int
    cached_tokens: int = 0
    latency_ms: float
    estimated_cost_usd: float

class GeminiClient:
    def __init__(self, gemini_api_key: str | None = None, client = None):
        if client:
            self.client = client
        else:
            if gemini_api_key:
                self.api_key = gemini_api_key
            else:
                self.api_key = os.getenv("GEMINI_API_KEY")
            if not self.api_key:
                raise ValueError("GEMINI_API_KEY not set")
            self.client = genai.Client(api_key=self.api_key)

    def generate(self, prompt: str, model: str = "gemini-3.5-flash-lite", max_retries: int = 3, temperature: float = 0.0, system_instruction: str | None = None) -> LLMResponse:
        if max_retries <= 0:
            raise ValueError("max_retries must be greater than 0")
        if model not in PRICES_LIST:
            raise ValueError(f"Model {model} not supported")
        price_input = PRICES_LIST[model]["input_tokens"]
        price_output = PRICES_LIST[model]["output_tokens"]
        start = time.perf_counter()
        for attempt in range(max_retries):
            try:
                response = self.client.models.generate_content(model=model, contents=prompt,config=types.GenerateContentConfig(temperature=temperature, system_instruction=system_instruction))
                break
            except errors.APIError as e:
                if e.code not in RETRYABLE_CODES or attempt == max_retries - 1:
                    raise
            except (TimeoutError, ConnectionError):
                if attempt == max_retries - 1:
                    raise
            time.sleep((2 ** attempt) + random.uniform(0, 0.5))
        response_meta = response.usage_metadata
        input_tokens = 0
        output_tokens = 0
        cached_tokens = 0
        if response_meta:
            input_tokens = response_meta.prompt_token_count or 0
            output_tokens = (response_meta.candidates_token_count or 0) + (response_meta.thoughts_token_count or 0)
            cached_tokens = response_meta.cached_content_token_count or 0
        cost = (input_tokens / 1_000_000) * price_input + (output_tokens / 1_000_000) * price_output
        latency_ms = (time.perf_counter() - start) * 1000
        return LLMResponse(
            response_message=response.text or "",
            model_name=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cached_tokens=cached_tokens,
            latency_ms=latency_ms,
            estimated_cost_usd=cost,
        )