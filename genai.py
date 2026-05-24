'''import nltk 
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize
sample="I love dogs because they are cute"
tokens=nltk.word_tokenize(sample.lower())
print("Tokens:",tokens)'''

#n-gram models in nltk
'''import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams
statement='We are going to go to Paris tomorrow'
tokens=nltk.word_tokenize(statement)
print("Tokens:",tokens)
unigrams=nltk.ngrams(tokens,1)
bigrams=nltk.ngrams(tokens,2)
trigrams=nltk.ngrams(tokens,3)
print("Unigram:",list(unigrams))
print("Bigram:", list(bigrams))
print("Trigram:", list(trigrams))'''

import sklearn
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

texts = [
  'I love programming.', 'Python is amazing.',
  'I enjoy machine learning.', 'The weather is nice today.', 'I like algo.',
  'Machine learning is fascinating.', 'Natural Language Processing is a part of AI.'
]

labels = [
  'tech', 'tech', 'tech', 'non-tech', 'tech', 'tech', 'tech'
]

vectorizer=CountVectorizer()
x=vectorizer.fit_transform(texts)

x_train,x_test,y_train,y_test=train_test_split(x,labels,test_size=0.2,random_state=42)

model=MultinomialNB()

model.fit(x_train,y_train)
y_pred=model.predict(x_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)