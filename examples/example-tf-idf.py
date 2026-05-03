'''
    tf-idf example


    Note:
        in the third sentence, the word "the" receives a higher score.
    
        this is because the corpus is very small.
    
        In a real-world scenario with thousands of documents, 
        "the" would appear in nearly every document, 
        while a word like "friends" might appear in only 1% of them. 
        This would make the IDF for "friends" very large, easily overcoming the high TF of "the."
    
    
'''


from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "The cat sat on the mat",
    "The dog sat on the log",
    "The cat and the dog are friends"
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)

# Convert to a readable format
feature_names = vectorizer.get_feature_names_out()
dense_matrix = tfidf_matrix.toarray()

# Print scores for each document
for i, doc in enumerate(documents):
    print(f"Document {i+1}: {doc}")
    for term, score in zip(feature_names, dense_matrix[i]):
        if score > 0:
            print(f"  {term}: {score:.3f}")
    print()
    
   