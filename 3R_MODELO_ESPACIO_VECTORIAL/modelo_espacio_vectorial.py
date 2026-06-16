
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Documentos de ejemplo
docs = [
    "El veloz zorro marrón salta sobre el perro perezoso.",
    "Un perro marrón persiguió al zorro.",
    "El perro es perezoso."
]

# Convertir documentos a vectores usando TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(docs)

# Calcular la similitud del coseno entre los documentos
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Graficar la matriz de similitud
plt.figure(figsize=(8,6))
sns.heatmap(cosine_sim, annot=True, cmap="Blues", xticklabels=[f"Doc{i+1}" for i in range(len(docs))], yticklabels=[f"Doc{i+1}" for i in range(len(docs))])
plt.title("Matriz de Similitud del Coseno")
plt.show()
