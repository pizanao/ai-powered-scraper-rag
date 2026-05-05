<div align="center">

# :hotsprings: AI-Powered Scraper with RAG

**Project combining web scraping, cleaning, structured AI enrichment, local embeddings, retrieval and RAG-style question
answering over scraped content. It runs offline by default and can optionally use OpenAI-compatible APIs.**

[![BeautifulSoup](https://img.shields.io/badge/Beautiful-Soup-0C4B44?style=flat-square&logo=bs4)](https://www.crummy.com/software/BeautifulSoup/)
[![Playwright](https://img.shields.io/badge/E2E-Playwright-48BA4B?style=flat-square&logo=playwright)](https://playwright.dev)
[![Lang-Chain](https://img.shields.io/badge/Lang-Chain-45BA4B?style=flat-square-orange&logo=langchain)](https://docs.langchain.com)

</div>

---
## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.cli serve-demo --host 127.0.0.1 --port 9000
```

Another terminal:

```bash
python -m app.cli scrape --base-url http://127.0.0.1:9000 --output-dir output
python -m app.cli ask --question "What are the risks in biometric attendance rollout?" --output-dir output
```

## Optional LLM

Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY=...`. The default local provider is deterministic and safe for demos.

## Video

```bash
cd playwright && npm install && npx playwright install chromium && npm run demo:video
```

<div align="center">

Built with Python + Selenium &nbsp;·&nbsp; by Daniel Pizani &nbsp;·&nbsp; No magic — just code

</div>
