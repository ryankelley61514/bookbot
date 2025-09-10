def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_chars(text):
    char_dict = {}
    for char in text:
        c = char.lower()
        if c in char_dict:
            char_dict[c] += 1
        else:
            char_dict[c] = 1
    return char_dict

def generate_report_data(dict=None):
    
    def sort_on(dict):
        return dict["num"]

    char_list = []
    for item in dict:
        if item.isalpha():
            list_entry = {
                "char": item,
                "num": dict[item]
            }
            char_list.append(list_entry)
    char_list.sort(reverse=True, key=sort_on)
    return char_list