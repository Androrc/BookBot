import sys
from stats import count_words, count_char, sort_on

def get_book_text(path_to_file):
    
    # Open the book file and return its full contents as a string
    with open(path_to_file, encoding = "UTF-8") as f:
        file_contents = f.read()
        
        return file_contents
     
def main():

   # Check if the user provided the path to the book as an argument
   if len(sys.argv) != 2:
      print("Usage: python3 main.py <path_to_book>")
      sys.exit(1)

   # Read the complete text of the book
   book_text = get_book_text(sys.argv[1])

   # Generate character statistics and sort by frequency
   char_counts = count_char(book_text)
   sorted_chars = sort_on(char_counts)

   print("============ BOOKBOT ============")
   print(f"Analyzing book found at {sys.argv[1]}...") 
   print("----------- Word Count ----------")
   print(f"Found {count_words(book_text)} total words")
   print("--------- Character Count -------")

   # Display only alphabetic characters (ignore spaces, numbers, and symbols)
   for item in sorted_chars:
    if item["char"].isalpha():
        print(f"{item['char']}: {item['num']}")

   print("============= END ===============")
   
main()