"""ShikkhaLM: offline Bangla science textbook search and extractive answers.

The prototype indexes short textbook-style passages with TF-IDF and returns
the most relevant passage as the answer, with its source title. It runs fully
offline and needs no external model download.
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

TOKEN_RE = re.compile(r"[\w\u0980-\u09FF]+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


class ShikkhaLM:
    def __init__(self, passages: list[dict]):
        self.passages = passages
        self.doc_tokens = [tokenize(p["title"] + " " + p["text"]) for p in passages]
        n = len(passages)
        df = Counter()
        for tokens in self.doc_tokens:
            df.update(set(tokens))
        self.idf = {t: math.log((1 + n) / (1 + c)) + 1 for t, c in df.items()}
        self.doc_vectors = [self._vector(tokens) for tokens in self.doc_tokens]

    def _vector(self, tokens: list[str]) -> dict[str, float]:
        counts = Counter(tokens)
        vec = {t: (1 + math.log(c)) * self.idf.get(t, 1.0) for t, c in counts.items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        return {t: v / norm for t, v in vec.items()}

    def search(self, question: str, top_k: int = 3) -> list[dict]:
        qvec = self._vector(tokenize(question))
        scored = []
        for passage, dvec in zip(self.passages, self.doc_vectors):
            score = sum(qvec.get(t, 0.0) * w for t, w in dvec.items())
            scored.append({**passage, "score": round(score, 4)})
        return sorted(scored, key=lambda x: x["score"], reverse=True)[:top_k]

    def answer(self, question: str) -> dict:
        best = self.search(question, top_k=1)[0]
        return {
            "question": question,
            "answer": best["text"],
            "source": best["title"],
            "score": best["score"],
        }


def load_default() -> ShikkhaLM:
    path = Path(__file__).with_name("passages.json")
    return ShikkhaLM(json.loads(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    tutor = load_default()
    print(json.dumps(tutor.answer("সালোকসংশ্লেষণ কী?"), ensure_ascii=False, indent=2))
