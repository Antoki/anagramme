from . import get_random_anagram

def main():
    word = input("Enter a word: ")
    n = int(input("Enter the number of anagrams to generate: "))
    print(get_random_anagram(word, n))

if __name__ == "__main__":
    main()
