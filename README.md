# RAG Evaluation Recipes

Small, runnable Python examples for understanding retrieval before connecting a language model: chunking, BM25 ranking, Reciprocal Rank Fusion, permission filtering and recall at k.

Prepared by **[Cadrance AI](https://cadranceai.com)**. All examples use fictional fixtures, run locally and use the Python standard library. No model download, external service or API key is required.

## Requirements

Python 3.11 or newer. No packages to install.

## Run the examples

From the repository directory:

```bash
python run_examples.py
```

Or run a single example:

```bash
python examples/bm25_search.py
python examples/recall_at_k.py
```

On Windows, `py -3` can be used instead of `python` if needed. Run without Python's `-O` option so the embedded assertions remain enabled.

## What is included

| Example | What it demonstrates |
| --- | --- |
| `chunk_strategies.py` | Fixed-size character chunks with overlap, and paragraph splitting. |
| `bm25_search.py` | Lexical ranking of a small in-memory document collection. |
| `hybrid_rrf.py` | Rank fusion of supplied result lists, with duplicate-ID checks. |
| `permissions_search.py` | Filtering documents using trusted groups before searching their text. |
| `recall_at_k.py` | Retrieval recall from relevant and retrieved source IDs. |

`templates/en/evaluation.csv` and `templates/fr/evaluation.csv` help record questions, expected sources, citations, abstention and permission checks.

## Expected results

The runner reports each successful script and exits with an error if an embedded check fails. For example, the BM25 fixture ranks its fictional invoice document first; the fusion fixture ranks the document appearing in both input lists first. The permission fixture excludes documents outside the supplied trusted group.

## Limits

These scripts are independent teaching recipes, not an integrated RAG application. They do not generate answers or measure the factual accuracy of an LLM. Recall alone does not establish answer quality. The permission example does not implement authentication or a production authorization system. The fixtures are not representative evidence for a real document collection.

## Further reading

- [Technical tutorials](https://cadranceai.com/tutorials)
- [Retrieval metrics calculator](https://cadranceai.com/retrieval-metrics-calculator)
- [Discuss a document assistant](https://cadranceai.com/contact)

French resources: [outils IA](https://cadranceai.com/fr/outils-ia-gratuits).
