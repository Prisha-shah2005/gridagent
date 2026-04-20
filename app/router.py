from app.vector_store import vector_db

def route_post_to_bots(post_content: str, threshold: float = 1.5):
    """
    Lower score = more similar (FAISS uses distance)
    So we accept scores BELOW threshold
    """

    results = vector_db.similarity_search_with_score(post_content, k=3)

    matched_bots = []

    for doc, score in results:
        print(f"DEBUG -> Bot: {doc.metadata['id']}, Score: {score}")

        if score < threshold:  # LOWER = better match
            matched_bots.append(doc.metadata["id"])

    return matched_bots