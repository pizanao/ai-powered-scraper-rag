import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from app.code_agent import CodeAgent
from app.models import RawPage


class Spider:
    def __init__(self, base_url: str, timeout: int = 15):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'MindriftPortfolioAIScraper/0.1'})
        self.agent = CodeAgent()

    def discover(self):
        r = self.session.get(self.base_url, timeout=self.timeout)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        return sorted(
            {urljoin(self.base_url, a.get('href')) for a in soup.select('a.article-link,a[href*="/articles/"]') if
             a.get('href')})

    def extract(self, url):
        r = self.session.get(url, timeout=self.timeout)
        r.raise_for_status()
        s = self.agent.choose(r.text)
        soup = BeautifulSoup(r.text, 'html.parser')
        title = soup.select_one(s.title).get_text(' ', strip=True)
        body = soup.select_one(s.body).get_text(' ', strip=True)
        self.agent.validate(title, body)
        return RawPage(url=url, title=title, body=body)

    def crawl(self):
        return [self.extract(u) for u in self.discover()]
