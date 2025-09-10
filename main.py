import sys
from stats import get_num_words, get_num_chars, generate_report_data

def get_book_text(path):
    with open(path) as f:
        return f.read()
    
def generate_report(path):
    book_text = get_book_text(path)
    book_word_count = get_num_words(book_text)
    book_char_count = get_num_chars(book_text)
    report_data = generate_report_data(book_char_count)

    data_string = ""
    for data in report_data:
        data_string += f"{data['char']}: {data['num']}\n"

    return f"""============ BOOKBOT ============
Analyzing book found at {path}...
----------- Word Count ----------
Found {book_word_count} total words
--------- Character Count -------
{data_string.strip()}
============= END ===============
    """

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    print(generate_report(sys.argv[1]))

main()