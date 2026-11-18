from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TfidfSearch:
    def __init__(self, documents):
        self.documents = documents
        self.doc_ids = [doc["id"] for doc in documents]

        corpus = [
            doc["title"] + " " + doc["content"]
            for doc in documents
        ]

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.document_vectors = self.vectorizer.fit_transform(corpus)

    def search(self, query, top_k=3):
        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        return [
            {
                "id": self.doc_ids[index],
                "score": float(scores[index])
            }
            for index in ranked_indices
        ]
