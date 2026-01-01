def count_words_in_string(input_string):
    return len(input_string.split())

def create_char_dict(input_string):
    char_dict = {}

    for i in range(len(input_string)):
        c = input_string[i].lower()
        if c not in char_dict:
            char_dict[c] = 1
        else:
            char_dict[c] += 1

    return char_dict 

def sort_dict_by_int_helper(input_dict):
    return input_dict["num"]

def sort_dict_by_int(input_dict):
    output_list = []

    for item in input_dict:
        sub_dict = {}
        sub_dict["char"] = item
        sub_dict["num"] = input_dict[item]
        output_list.append(sub_dict)

    output_list.sort(key=sort_dict_by_int_helper,reverse=True)
    return output_list