import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Documentos de ejemplo
documents = {
"doc1": "Los egipcios construyeron las pirámides y desarrollaron una escritura jeroglífica.",
"doc2": "La civilización romana fue una de las más influyentes en la historia occidental.",
"doc3": "Los mayas eran expertos astrónomos y tenían un avanzado sistema de escritura.",
"doc4": "La antigua Grecia sentó las bases de la democracia y la filosofía moderna.",
"doc5": "Los sumerios inventaron la escritura cuneiforme y fundaron las primeras ciudades."
}

# Preprocesamiento: Tokenización y eliminación de stopwords
stop_words = set(stopwords.words('spanish'))

def preprocess(text):
    tokens = word_tokenize(text.lower())  # Convertir a minúsculas y tokenizar
    return set([word for word in tokens if word.isalnum() and word not in stop_words])

# Índice invertido (palabra clave → documentos donde aparece)
index = {}
for doc_id, text in documents.items():
    words = preprocess(text)
    for word in words:
        if word not in index:
            index[word] = set()
        index[word].add(doc_id)

# Función para búsqueda booleana
def boolean_search(query):
    terms = query.split()  # Separar los términos
    result_set = set(documents.keys())  # Comenzamos con todos los documentos

    i = 0
    while i < len(terms):
        term = terms[i]
        if term == "AND":
            i += 1
            result_set &= index.get(terms[i], set())  # Intersección (AND)
        elif term == "OR":
            i += 1
            result_set |= index.get(terms[i], set())  # Unión (OR)
        elif term == "NOT":
            i += 1
            result_set -= index.get(terms[i], set())  # Diferencia (NOT)
        else:
            result_set &= index.get(term, set())  # Primera palabra
        i += 1

    return result_set

while True:
    consulta = input("Consulta: ")
    if consulta.lower() == "salir":
        break
    else:
        print(boolean_search(consulta))