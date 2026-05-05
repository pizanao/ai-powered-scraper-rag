from pathlib import Path

from app.config import Settings
from app.crawler import Spider
from app.io import ensure_dir, dump_json, dump_csv, load_json
from app.llm import provider
from app.models import EnrichedRecord, Answer
from app.vector import Store, Doc


def scrape(settings: Settings):
    out = ensure_dir(settings.output_dir)
    pages = Spider(settings.base_url, settings.timeout_seconds).crawl()
    llm = provider(settings)
    rows = [llm.enrich(p) for p in pages]
    dump_json(out / 'ai_enriched_records.json', rows)
    dump_csv(out / 'ai_enriched_records.csv', rows)
    return out / 'ai_enriched_records.json', out / 'ai_enriched_records.csv', len(rows)


def build_store(records):
    s = Store()
    for r in records:
        s.add(
            Doc(f'{r.title}. {r.summary}. Category: {r.category}. Keywords: {", ".join(r.keywords)}. Risks: {", ".join(r.risk_flags)}',
                r.url, r.title))
    return s


def ask(settings: Settings, question: str):
    path = Path(settings.output_dir) / 'ai_enriched_records.json'
    if not path.exists():
        scrape(settings)
    records = [EnrichedRecord.model_validate(x) for x in load_json(path)]
    hits = build_store(records).search(question, 3)
    answer = Answer(question=question, answer='Based on scraped evidence: ' + ' '.join([d.text for d, _ in hits])[:700],
                    sources=[d.source for d, _ in hits])
    dump_json(Path(settings.output_dir) / 'rag_answer.json', answer)
    return answer
