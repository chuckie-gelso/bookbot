import sys
from stats import count_words_in_string, create_char_dict, sort_dict_by_int

def get_book_text(filepath):
    file_contents = ""
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def generate_report(filepath):
    fulltext = get_book_text(filepath)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words_in_string(fulltext)} total words")
    print("--------- Character Count -------")
    for item in sort_dict_by_int(create_char_dict(fulltext)):
        if item["char"].isalpha():
            print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")
    return

def main():
    if len(sys.argv) != 2:
        print("[ERROR] Ensure correct Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    generate_report(sys.argv[1])
    sys.exit(0)

main()