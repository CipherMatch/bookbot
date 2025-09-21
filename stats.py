def get_num_words(book):

    words = book.split()

    return words

def count_chars(book):
    book = book.lower()
    char_list = {}

    for char in book:
        if char in char_list:
            char_list[char] += 1
        else:
            char_list[char] = 1

    return char_list

def sort_char_count(counts):
    return counts["num"]
