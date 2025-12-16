from stats import get_word_count
from stats import count_characters
from stats import sort_characters
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text(sys.argv[1])
    word_count = get_word_count(book_text)
    char_counts = count_characters(book_text)
    sorted_characters = sort_characters(char_counts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count -----------")
    print(f"Found {word_count} total words")
    print("--------- Character  Count -------")
    for ch in sorted_characters:
        count = ch["num"]
        letter = ch["char"]
        if letter.isalpha():
            print(f"{letter}: {count}")
    print("============= END ==============")
        

main()