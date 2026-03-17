def count_words(file_contents):
   
    # Split the text into words and return the total count
    words_list = file_contents.split()
    return len(words_list)

def count_char(file_contents):
   
    # Count the frequency of each character in the text (case-insensitive)
    dict_char = {}
    lower_text = file_contents.lower()
    
    for char in lower_text:
        if char in dict_char:
            dict_char[char] += 1
        else:
            dict_char[char] = 1
    
    return dict_char

# Auxiliary function used to sort the list by the 'num' value
def aux_sort_func(val):
    return val["num"]

def sort_on(dict_char):

    # Convert the character dictionary into a list of dictionaries
    # and sort it from most frequent to least frequent
    sorted_list = []

    for char, num in dict_char.items():
        aux_dict = {"char": char, "num": num}
        sorted_list.append(aux_dict)
    
    sorted_list.sort(reverse=True, key=aux_sort_func)

    return sorted_list
