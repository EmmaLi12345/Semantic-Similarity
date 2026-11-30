'''Semantic Similarity: starter code
Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''
import math
def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as
    described in the handout for Project 3.
    '''
    sum_of_squares = 0.0
    for x in vec:
        sum_of_squares += vec[x] * vec[x]
    return math.sqrt(sum_of_squares)

def cosine_similarity(vec1, vec2):
    key1 = list(vec1) #set this as default key 
    key2 = list(vec2) 

    numerator = 0

    in_vec1 = False 
    in_vec2 = False 
    for key in key2: #adds keys in key2 that are not in key1 to key1 
        if key in key1: 
            pass 
        else: 
            key1.append(key)

    for i in range(len(key1)): #adds to numerator if the key exists in both vec1 and vec2
        if key1[i] in vec1: 
            in_vec1 = True 
        if key1[i] in vec2: 
            in_vec2 = True 
        if in_vec1 == True and in_vec2 == True: 
            numerator += vec1[key1[i]] * vec2[key1[i]]
        else: 
            in_vec1 = False 
            in_vec2 = False 

    value1 = list(vec1.values())
    value2 = list(vec2.values())
    denominator1 = 0 
    denominator2 = 0 

    for num in value1: 
        denominator1 += num*num 
    for num in value2: 
        denominator2 += num*num 

    denominator = (denominator1 * denominator2)**0.5

    if denominator == 0: 
        return "not possible - denominator is 0"
    
    return numerator / denominator 
    
    
def build_semantic_descriptors(sentences): #search up how does this avoid O(n^2)
    terms = []
    semantic = {}
    
    for i in range(len(sentences)): #adds all unique words in that sentence to terms 
        terms = []
        for word in sentences[i]: 
            if word not in terms: 
                terms.append(word) 

        for j in range(len(terms)): #make the keys for the dictionary 
            if terms[j] not in semantic:
                semantic[terms[j]] = {}
    
            for k in range(len(terms)): #creates the values of the keys in semantics
                if terms[j] != terms[k]: 
                    if terms[k] not in semantic[terms[j]]: 
                        semantic[terms[j]][terms[k]] = 1 
                    else: 
                        semantic[terms[j]][terms[k]] += 1 
    

def build_semantic_descriptors_from_files(filenames):
    pass

def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    

def run_similarity_test(filename, semantic_descriptors, similarity_fn):
    pass