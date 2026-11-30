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
        in_vec1 = False
        in_vec2 = False 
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
        return float(-1)
    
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

    return semantic 
    

def build_semantic_descriptors_from_files(filenames):
    text = "" #to hold contents of file text
    for filename in filenames:
        f = open(filename, "r", encoding="latin1") #open file and encode so we can read it (latin)
        text = text + f.read() + " "  #read file and add to text, "" means add space at ed
        f.close() #stop reading file


    text = text.lower() #make all lowercase


    text = text.replace("!", ".")
    text = text.replace("?", ".") #so all ends with ., so we can split later


    text = text.replace(",", " ") #remove all other punctuation
    text = text.replace("-", " ")
    text = text.replace(":", " ")
    text = text.replace(";", " ")


    sentences = [] # list to put sentences in, each sentence is a list of words
    for sentence in text.split("."): #cut one sentence into list of word, splits on periods
        words = sentence.split() #skip empty sentences
        if len(words) > 0:
            sentences.append(words)

    return build_semantic_descriptors(sentences) #return list using b)


def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    if len(choices) == 0: 
        return None 
    
    best_choice = choices[0] #assume first choice is best, score negative so other scores will be higher
    best_score = -2 #less than least possible (-1, least cosine similarity)


    for choice in choices: #go through choices in order
        if word not in semantic_descriptors or choice not in semantic_descriptors: #word missing -> cosine similarity is -1
            score = -1
        else:
            score = similarity_fn(semantic_descriptors[word], semantic_descriptors[choice]) #compare descriptor dictionaries


        if score > best_score: #replace if score is bigger than best, avoids tie (no =)
            best_score = score
            best_choice = choice


    return best_choice #return the best choice
 

def run_similarity_test(filename, semantic_descriptors, similarity_fn):
    correct = 0 
    total = 0 

    f = open(filename, "r", encoding="latin1")
    lines = f.readlines()
    f.close 

    for i in range(len(lines)): 
        section = lines[i].split() 

        if len(section) <= 0: 
            pass 
        else: 
            question = section[0]
            answer = section[1]
            options = section[2:]

            find = most_similar_word(question, options, semantic_descriptors, similarity_fn)

            total += 1 
            if find == answer: 
                correct += 1 

    if total != 0: 
        return (correct / total) * 100

    return float(0)
