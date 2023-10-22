# import json
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# vectorizer = TfidfVectorizer()
# # Sample arrays
#
#
# def matcheArrys(arrayX, arrayY):
#
#     vectorsX = vectorizer.fit_transform(arrayX)
#     vectorsY = vectorizer.transform(arrayY)
#
#     similarity_matrix = cosine_similarity(vectorsX, vectorsY)
#     matches = {}
#
#     for i, x in enumerate(arrayX):
#         index = similarity_matrix[i].argmax()
#         matches[x] = arrayY[index]
#
#     return matches
