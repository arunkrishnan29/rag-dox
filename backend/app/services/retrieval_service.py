import re
from rank_bm25 import BM25Plus


def tokenize(text: str) -> list[str]:
    """
    Convert text into lowercase tokens.

    Example:
    'Annual Leave Policy'
    becomes
    ['annual', 'leave', 'policy']
    """

    return re.findall(r"\b\w+\b", text.lower())


def retrieve_relevant_chunks(
    query: str,
    chunks: list[dict],
    top_k: int = 3
) -> list[dict]:
    """
    Find the most relevant document chunks
    using BM25 ranking.
    """

    if not query.strip():
        return []

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    if not chunks:
        return []

    # Tokenize all document chunks
    tokenized_corpus = [
        tokenize(chunk["text"])
        for chunk in chunks
    ]

    # Remove empty chunks
    valid_items = [
        (chunk, tokens)
        for chunk, tokens in zip(chunks, tokenized_corpus)
        if tokens
    ]

    if not valid_items:
        return []

    valid_chunks, corpus = zip(*valid_items)

    # Build BM25 search index
    bm25 = BM25Plus(list(corpus))

    # Tokenize user question
    tokenized_query = tokenize(query)

    if not tokenized_query:
        return []

    # Calculate relevance scores
    scores = bm25.get_scores(tokenized_query)

    # Rank chunks by score
    ranked_indices = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    results = []

    for index in ranked_indices[:top_k]:

        score = float(scores[index])

        # Ignore chunks with no matching terms
        if not set(tokenized_query) & set(corpus[index]):
            continue

        result = dict(valid_chunks[index])
        result["score"] = score

        results.append(result)

    return results