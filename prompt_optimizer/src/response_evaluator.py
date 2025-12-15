from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate_response(prompt, response):
    texts = [prompt, response]
    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(texts)

    similarity = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    score = round(similarity * 10, 2)

    return score
