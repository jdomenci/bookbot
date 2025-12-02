def get_num_words(fulltext):
    words = fulltext.split()
    wordcount = len(words)
    return wordcount

def get_num_chars(fulltext):
    chardict = {}

    for char in fulltext:
        lowchar = char.lower()
        if lowchar in chardict:
            chardict[lowchar] += 1
        else:
            chardict[lowchar] = 1
    
    return chardict

def sort_num_chars(chardict):
    sortdict = []

    for key in chardict:
        if key.isalpha() == True:
            data = {
                "char": key,
                "num": chardict[key]
            }
            sortdict.append(data)
        else:
            continue

    sortdict.sort(key = lambda item: item['num'], reverse=True)
    return sortdict
    
