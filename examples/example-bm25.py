'''
    example for BM25

'''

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
print(bm25.idf)

# 2. Fix the IDF dictionary
# rank_bm25-0.2.2 does not use the +1 smoothing
#       and returns negative scores in get_scores()
# We take the existing negative IDFs and apply the '+ 1' smoothing
for word in bm25.idf:
    # Reverse the log to get the original ratio, add 1, and re-log
    bm25.idf[word] = np.log(np.exp(bm25.idf[word]) + 1)

print(bm25.idf)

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
    
