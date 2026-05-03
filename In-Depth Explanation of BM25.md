### **In-Depth Explanation of BM25 (Best Match 25)**

BM25 is a **probabilistic retrieval function** derived from the **Binary Independence Model** and the **Robertson-Spärck Jones (RSJ) model**. It is widely regarded as one of the most effective and robust ranking functions for information retrieval, especially in modern search engines like Elasticsearch and Apache Lucene.

---

## **1. Core Idea**

BM25 improves upon TF-IDF by addressing two key limitations:

- **Term Frequency Saturation**: In TF-IDF, the importance of a term increases linearly with its frequency in a document. BM25 introduces a **saturation point**, after which additional occurrences of a term contribute less to its relevance score.
- **Document Length Normalization**: Longer documents tend to have higher term frequencies simply because they contain more words. BM25 normalizes for document length, ensuring fairness in ranking.

---

## **2. Mathematical Formulation**

The BM25 score for a document d given a query Q (comprising terms q1​,q2​,...,qn​) is computed as:

$$
Score(D,Q)=i=1∑n​IDF(qi​)⋅f(qi​,D)+k1​⋅(1−b+b⋅avgdl∣D∣​)f(qi​,D)⋅(k1​+1)​
$$

Where:

- $f(qi​,D)$: Frequency of term qi​ in document D.
- $∣D∣$: Length of document D (in words).
- $avgdl$: Average document length in the corpus.
- $k1$​: Controls term frequency saturation (typical value: 1.2–2.0).
- $b$: Controls document length normalization (typical value: 0.75).

---

### **Inverse Document Frequency (IDF) in BM25**

$$
IDF(qi​)=log(n(qi​)+0.5N−n(qi​)+0.5​)
$$

- $N$: Total number of documents in the corpus.
- $n(qi​)$: Number of documents containing term qi​.

---

## **3. Key Parameters**

- **$k1$​**: Higher values reduce the effect of term frequency saturation.
- **$b$**: Controls how much document length affects the score. $b=0$ ignores length, $b=1$ fully normalizes.

---

## **4. Example Calculation**

### **Corpus Example**

- **Doc1**: "The cat sat on the mat"
- **Doc2**: "The dog sat on the log"
- **Doc3**: "The cat and the dog are friends"

### **Query**: "cat dog"

#### **Step 1: Compute IDF for "cat" and "dog"**

- $N=3$
- $n(cat)=2, n(dog)=2$
- $IDF(cat)=log(2+0.53−2+0.5​)=log(0.6)≈−0.2218$
- $IDF(dog)=log(2+0.53−2+0.5​)=log(0.6)≈−0.2218$

*(Note: IDF is often kept positive by adding 1 or using absolute values in practice.)*

#### **Step 2: Compute BM25 Score for Doc1**

- $ ( f(\text{cat}, \text{Doc1}) = 1 )$, $( f(\text{dog}, \text{Doc1}) = 0 ) $
- $ ( |D_1| = 6 ), ( \text{avgdl} = 5 ) $  (average length of all documents)
- Assume $( k_1 = 1.2 )$ , $( b = 0.75 )$

$$
\text{Score}(\text{Doc1}, \text{cat}) = \text{IDF}(\text{cat}) \cdot \frac{1 \cdot (1.2 + 1)}{1 + 1.2 \cdot \left(1 - 0.75 + 0.75 \cdot \frac{6}{5}\right)} \approx -0.2218 \cdot \frac{2.2}{1 + 1.2 \cdot 1.05} \approx -0.2218 \cdot 0.95 \approx -0.211
$$

*(In practice, scores are often normalized or adjusted to be positive.)*

---

## **5. Python Example**

Let’s use the `rank_bm25` library to compute BM25 scores for our corpus:

### **Output**

```python


from rank_bm25 import BM25Okapi
import numpy as np

# Sample corpus
corpus = [
    "The cat sat on the mat",
    "The dog sat on the log",
    "The cat and the dog are friends"
]

# Tokenize the corpus
tokenized_corpus = [doc.split(" ") for doc in corpus]

# Initialize BM25
bm25 = BM25Okapi(tokenized_corpus)


# 2. Fix the IDF dictionary
# rank_bm25-0.2.2 does not use the +1 smoothing
#       and returns negative scores in get_scores()
# We take the existing negative IDFs and apply the '+ 1' smoothing
for word in bm25.idf:
    # Reverse the log to get the original ratio, add 1, and re-log
    bm25.idf[word] = np.log(np.exp(bm25.idf[word]) + 1)


# Query
query = "cat dog"
#query = "friends"
tokenized_query = query.split(" ")
print("query: ", tokenized_query, "\n")


# Compute BM25 scores
scores = bm25.get_scores(tokenized_query)

# Print scores
for i, score in enumerate(scores):
    print(f"Document {i+1}: {corpus[i]}")
  

print(f"  BM25 Score: {score:.4f}\n")



```

Document 1: The cat sat on the mat
  BM25 Score: 0.6714

Document 2: The dog sat on the log
  BM25 Score: 0.6714

Document 3: The cat and the dog are friends
  BM25 Score: 1.2516

---

## **6. Interpretation**

- **Document 3** scores highest because it contains both query terms ("cat" and "dog").
- **Documents 1 and 2** score equally because each contains only one query term.

---

## **7. Practical Considerations**

- **Preprocessing**: BM25 typically requires tokenization and stop word removal.
- **Parameter Tuning**: $k1$​ and $b$ can be tuned for specific datasets.
- **Efficiency**: BM25 is computationally efficient and works well for large-scale retrieval.

---

### **Summary**

BM25 is a **probabilistic ranking function** that improves upon TF-IDF by incorporating term frequency saturation and document length normalization. It is widely used in modern search engines for its effectiveness and adaptability.

---
