import json
import re

from app.models import RawPage, EnrichedRecord


class LocalProvider:
    def enrich(self, page: RawPage) -> EnrichedRecord:
        text = page.body.lower()
        keywords = [t for t in
                    ['scraping', 'api', 'payroll', 'biometric', 'security', 'validation', 'tenant', 'privacy', 'retry',
                     'audit'] if t in text]
        risks = [t for t in ['risk', 'downtime', 'privacy', 'failure', 'suspicious', 'inconsistent'] if t in text]
        category = 'Data Quality'
        if 'payroll' in text or 'api' in text:
            category = 'Integrations'
        elif 'biometric' in text:
            category = 'Operations'
        elif 'security' in text or 'tenant' in text:
            category = 'Security'
        summary = re.split(r'(?<=[.!?])\s+', page.body.strip())[0]
        return EnrichedRecord(url=page.url, title=page.title, summary=summary, category=category, keywords=keywords,
                              risk_flags=risks, confidence=.82)


class OpenAIProvider:
    def __init__(self, settings):
        from agno.models.ollama import Ollama
        self.client = Ollama(id="lfm2.5-thinking:1.2b")
        self.model = settings.llm_model

    def enrich(self, page: RawPage) -> EnrichedRecord:
        r = self.client.chat.completions.create(model=self.model, messages=[{'role': 'system',
                                                                             'content': 'Return compact JSON with summary, category, keywords, risk_flags, confidence.'},
                                                                            {'role': 'user', 'content': page.body}],
                                                response_format={'type': 'json_object'})
        data = json.loads(r.choices[0].message.content)
        return EnrichedRecord(url=page.url, title=page.title, **data)


def provider(settings):
    return OpenAIProvider(settings) if settings.llm_provider.lower() == 'openai' else LocalProvider()
