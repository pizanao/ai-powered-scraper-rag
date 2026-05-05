import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv('BASE_URL', 'http://127.0.0.1:9000')
    output_dir: str = os.getenv('OUTPUT_DIR', 'output')
    llm_provider: str = os.getenv('LLM_PROVIDER', 'local')
    llm_model: str = os.getenv('LLM_MODEL', 'gpt-4.1-mini')
    openai_api_key: str | None = os.getenv('OPENAI_API_KEY') or None
    timeout_seconds: int = int(os.getenv('TIMEOUT_SECONDS', '15'))
