#!/usr/bin/env python3
"""Inverted index — full-text search engine core."""
import re, math, sys

class InvertedIndex:
    def __init__(self): self.index = {}; self.docs = {}; self.doc_count = 0
    def add(self, doc_id, text):
        self.docs[doc_id] = text; self.doc_count += 1
        terms = re.findall(r"\w+", text.lower())
        tf = {}
        for t in terms: tf[t] = tf.get(t, 0) + 1
        for term, count in tf.items():
            if term not in self.index: self.index[term] = {}
            self.index[term][doc_id] = count / len(terms)
    def search(self, query, top_k=10):
        terms = re.findall(r"\w+", query.lower())
        scores = {}
        for term in terms:
            if term not in self.index: continue
            idf = math.log(self.doc_count / len(self.index[term]))
            for doc_id, tf in self.index[term].items():
                scores[doc_id] = scores.get(doc_id, 0) + tf * idf
        return sorted(scores.items(), key=lambda x: -x[1])[:top_k]

if __name__ == "__main__":
    idx = InvertedIndex()
    docs = {"d1": "the quick brown fox", "d2": "the lazy brown dog",
            "d3": "quick fox jumps high", "d4": "lazy dog sleeps well"}
    for did, text in docs.items(): idx.add(did, text)
    q = " ".join(sys.argv[1:]) or "quick fox"
    results = idx.search(q)
    print(f"Query: '{q}'")
    for doc_id, score in results: print(f"  {doc_id} ({score:.3f}): {docs[doc_id]}")
