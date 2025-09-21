import sys

from stats import get_num_words, count_chars, sort_char_count

def get_book_text(path):
    
    with open(path) as f:
        file_contents = f.read()

    return file_contents

def main(filepath):
    
    #filepath = "books/frankenstein.txt"

    book = get_book_text(filepath)

    wc = get_num_words(book)

    char_counter = count_chars(book)

    counter_list = []
    for char in char_counter:
        tmp = {"char": char, "num": char_counter[char]}
        counter_list.append(tmp)

    counter_list.sort(reverse=True, key=sort_char_count)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {len(wc)} total words")
    print("--------- Character Count -------")
    for char in counter_list:
        if char["char"].isalpha():
            print(f"{char["char"]}: {char["num"]}")
    print("============= END ===============")


if len(sys.argv) == 2: 
    main(sys.argv[1])
else:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

