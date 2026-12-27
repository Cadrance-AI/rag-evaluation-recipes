"""Fictional retrieval example. Not a product benchmark or an answer-quality test."""

def recall_at_k(relevant_ids, retrieved_ids, k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError('k must be a positive integer')
    relevant = set(relevant_ids)
    if not relevant:
        return None  # Assess abstention separately for unanswerable questions.
    found = set(retrieved_ids[:k])
    return len(relevant & found) / len(relevant)

if __name__ == '__main__':
    assert recall_at_k({'a', 'b', 'c'}, ['a', 'x', 'b'], 3) == 2 / 3
    assert recall_at_k({'a'}, ['x', 'a'], 1) == 0
    assert recall_at_k({'a'}, ['a', 'a'], 2) == 1
    assert recall_at_k(set(), [], 3) is None
    print('Fictional retrieval checks passed; no model or product was evaluated.')
