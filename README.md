# ShikkhaLM — Offline AI Tutor for Bangla Science Textbooks

A Python prototype that searches Bangla science textbook passages and answers
students' questions offline from the retrieved passage, showing the source
title with every answer.

## How it works

- Passages are indexed with TF-IDF.
- A student's Bangla question is matched against the index with cosine
  similarity.
- The best-matching passage is returned as an extractive answer, so the tutor
  never invents text that is not in the book.
- Everything runs locally: no internet and no model download needed.

## Run

```bash
python shikkhalm.py
python -m pytest test_shikkhalm.py
```

## Author

Raisa Ahmed Mim
