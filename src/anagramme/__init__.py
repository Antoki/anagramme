import random
import math
from collections import Counter


def count_possible_anagrams(word):
    word = word.lower()
    n = len(word)
    letters_count = Counter(word)
    
    # Calculate numerator: factorial of total length
    numerator = math.factorial(n)
    
    # Calculate denominator: product of factorials of each letter's count
    denominator = 1
    for count in letters_count.values():
        denominator *= math.factorial(count)
    
    # Total number of unique anagrams
    return numerator // denominator


def get_all_anagrams(word):
    # Count the number of occurrences of each letter
    word = word.lower()
    letters_count = Counter(word)
    results = []
    
    def backtrack(current_anagram):
        # Exit condition: all letters have been used
        if len(current_anagram) == len(word):
            results.append("".join(current_anagram))
            return

        # Iterate through the available unique letters
        for char in letters_count:
            if letters_count[char] > 0:
                # 1. "Consume" a letter
                letters_count[char] -= 1
                current_anagram.append(char)
                
                # 2. Explore the next possibilities
                backtrack(current_anagram)
                
                # 3. "Return" the letter for other branches (backtracking)
                current_anagram.pop()
                letters_count[char] += 1

    backtrack([])
    return results


def get_random_anagram(word, n=1):
    if n <= 0:
        return []

    word = word.lower()
    possibles = count_possible_anagrams(word)
    if n >= possibles:
        return get_all_anagrams(word)
    
    elif (n > possibles / 2) or (n > 1000):
        all_anagrams = get_all_anagrams(word)
        return random.sample(all_anagrams, n)

    else:
        letters = list(word)
        results = set()
        
        while len(results) < n:
            random.shuffle(letters)
            results.add("".join(letters))
            
        return list(results)
