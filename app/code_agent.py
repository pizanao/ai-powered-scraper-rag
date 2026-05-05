from bs4 import BeautifulSoup
from dataclasses import dataclass


@dataclass
class ExtractionStrategy:
    article: str
    title: str
    body: str
    category: str


class CodeAgent:
    strategies = [ExtractionStrategy("[data-role='knowledge-article']", "[data-field='title']", "[data-field='body']",
                                     "[data-field='category']"), ExtractionStrategy('article', 'h1', 'section', 'p'),
                  ExtractionStrategy('body', 'h1', 'body', 'p')]

    def choose(self, html: str) -> ExtractionStrategy:
        soup = BeautifulSoup(html, 'html.parser')
        for s in self.strategies:
            if soup.select_one(s.article) and soup.select_one(s.title) and soup.select_one(s.body):
                return s
        raise ValueError('No valid extraction strategy')

    @staticmethod
    def validate(title, body):
        if len(title.strip()) < 3 or len(body.strip()) < 40:
            raise ValueError('Invalid extracted content')
