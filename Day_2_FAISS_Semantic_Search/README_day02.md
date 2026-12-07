# FAISS Semantic Search Assignment

## Task 6: Theory Questions

### 1. What is the difference between IndexFlatL2 and IndexFlatIP? When should we use each?

- **IndexFlatL2:** Uses Euclidean (L2) distance to find the nearest vectors. A lower distance indicates a closer match.
- **IndexFlatIP:** Uses inner product to compare vectors. A higher score indicates a stronger match.

**When to use:**
- Use IndexFlatL2 for distance-based similarity searches.
- Use IndexFlatIP for inner-product similarity searches. When vectors are normalized, inner product is equivalent to cosine similarity.

### 2. Why do we normalize embeddings before using cosine similarity?

Normalization converts embedding vectors into unit-length vectors. It removes the influence of vector magnitude and allows us to compare the direction of vectors.

This makes inner product equivalent to cosine similarity when vectors are normalized.

### 3. What does approximate mean in Approximate Nearest Neighbor (ANN) search? Why is it acceptable?

Approximate Nearest Neighbor search finds vectors that are very close to the query without guaranteeing the exact nearest neighbors.

It is useful for large datasets because it reduces search time and computational cost. A small loss in accuracy can be acceptable when faster search is more important.

**Note:** Our current implementation uses `IndexFlatL2`, which performs exact nearest-neighbor search. FAISS also supports approximate search using other index types.