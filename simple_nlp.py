import nltk
import spacy
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk import pos_tag, ne_chunk, Tree

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")

# Input sentence
text = "Apple is planning to build a new headquarters in London by 2026."

# Tokenization
tokens = word_tokenize(text)

# Stopword removal
stop_words = set(stopwords.words("english"))
filtered_tokens = [w for w in tokens if w.lower() not in stop_words]

# Stemming
stemmer = PorterStemmer()
stems = [stemmer.stem(w) for w in tokens]

# Lemmatization
lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w) for w in tokens]

# POS tagging
pos_tags = pos_tag(tokens)

# Named Entity Recognition
nltk_ner = ne_chunk(pos_tags)
spacy_doc = nlp(text)
spacy_ner = [(ent.text, ent.label_) for ent in spacy_doc.ents]

# Chunking (Noun Phrases)
grammar = "NP: {<DT>?<JJ>*<NN.*>+}"
chunk_parser = nltk.RegexpParser(grammar)
chunks = chunk_parser.parse(pos_tags)

# Function to print NLTK tree nicely
def print_tree(tree):
    for subtree in tree:
        if isinstance(subtree, Tree):
            print(f"{subtree.label()}: {' '.join(word for word, tag in subtree.leaves())}")
        else:
            print(subtree)

# Output
print("\nTOKENS:", tokens)
print("\nFILTERED TOKENS (No Stopwords):", filtered_tokens)
print("\nSTEMMING:", stems)
print("\nLEMMAS:", lemmas)
print("\nPOS TAGS:", pos_tags)
print("\nNLTK NER:")
print_tree(nltk_ner)
print("\nSPACY NER:", spacy_ner)
print("\nCHUNKS:")
print_tree(chunks)
