import math
import re
from collections import Counter
from dataclasses import dataclass


def tokens(t):
    return re.findall(r'[a-zA-Z][a-zA-Z0-9_-]+', t.lower())


def embed(t):
    c = Counter(tokens(t))
    n = math.sqrt(sum(v * v for v in c.values())) or 1
    return {k: v / n for k, v in c.items()}


def cos(a, b):
    return sum(a.get(k, 0) * b.get(k, 0) for k in set(a) | set(b))


@dataclass
class Doc:
    text: str
    source: str
    title: str


class Store:
    def __init__(self):
        self.docs = []
        self.vecs = []

    def add(self, d: Doc):
        self.docs.append(d)
        self.vecs.append(embed(d.text))

    def search(self, q, k=3):
        qv = embed(q)
        return sorted([(d, cos(qv, v)) for d, v in zip(self.docs, self.vecs)], key=lambda x: x[1], reverse=True)[:k]
