from nltk.util import ngrams
n=1
setance='Artificial Intelligence is a branch of computer science that focuses on creating intelligent machines capable of performing tasks that typically require human intelligence.'
unigram=ngrams(setance.split(),n)
for gram in unigram:
    print(gram)

n=2
setance='Artificial Intelligence is a branch of computer science that focuses on creating intelligent machines capable of performing tasks that typically require human intelligence.'
bigram=ngrams(setance.split(),n)
for gram in bigram:
    print(gram)

n=3
setance='Artificial Intelligence is a branch of computer science that focuses on creating intelligent machines capable of performing tasks that typically require human intelligence.'
Trigram=ngrams(setance.split(),n)
for gram in Trigram:
    print(gram)    