from stats import get_num_words, get_num_chars, sort_num_chars
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def main():
    # frankenstein = "books/frankenstein.txt"
    fulltext = get_book_test(sys.argv[1])
    num_words = get_num_words(fulltext)
    num_chars = get_num_chars(fulltext)
    sort_char = sort_num_chars(num_chars)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sort_char:
        print(f"{i['char']}: {i['num']}")
    print("============= END ===============")

def get_book_test(file):
    with open(file) as b:
        book = b.read()
    return book

main()