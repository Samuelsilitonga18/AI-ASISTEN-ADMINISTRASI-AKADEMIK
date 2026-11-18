from sentence_transformers import SentenceTransformer
import numpy as np


class SemanticSearch:
    def __init__(
        self,
        documents,
        model_name="intfloat/multilingual-e5-small"
    ):
        self.documents = documents
        self.doc_ids = [doc["id"] for doc in documents]

        self.model = SentenceTransformer(model_name)

        passages = [
            "passage: " + doc["title"] + ". " + doc["content"]
            for doc in documents
        ]

        self.document_embeddings = self.model.encode(
            passages,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True
        )

    def search(self, query, top_k=3):
        query_embedding = self.model.encode(
            ["query: " + query],
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False
        )

        scores = np.dot(
            self.document_embeddings,
            query_embedding[0]
        )

        ranked_indices = np.argsort(scores)[::-1][:top_k]

        return [
            {
                "id": self.doc_ids[index],
                "score": float(scores[index])
            }
            for index in ranked_indices
        ]
