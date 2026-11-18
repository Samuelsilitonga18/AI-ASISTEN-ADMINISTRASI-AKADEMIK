def precision_at_k(ranked_ids, relevant_ids, k=3):
    relevant = set(relevant_ids)
    retrieved = ranked_ids[:k]
    return sum(doc_id in relevant for doc_id in retrieved) / k


def recall_at_k(ranked_ids, relevant_ids, k=3):
    relevant = set(relevant_ids)
    if not relevant:
        return 0.0

    retrieved = ranked_ids[:k]
    found = sum(doc_id in relevant for doc_id in retrieved)
    return found / len(relevant)


def reciprocal_rank(ranked_ids, relevant_ids):
    relevant = set(relevant_ids)

    for rank, doc_id in enumerate(ranked_ids, start=1):
        if doc_id in relevant:
            return 1.0 / rank

    return 0.0
