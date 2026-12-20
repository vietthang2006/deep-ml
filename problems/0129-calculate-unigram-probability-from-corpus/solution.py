def unigram_probability(corpus: str, word: str) -> float:
    # Your code here
    tokenize = corpus.split()
    dictionary = {}
    lenth = 0
    for token in tokenize:
        if token not in dictionary:
            dictionary[token] = 0
        dictionary[token] += 1
        lenth += 1
    
    return 0 if word not in dictionary else dictionary[word] / lenth
