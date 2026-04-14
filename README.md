# anagramme

A simple Python package for mathematically calculating combinations and generating anagrams of words.

## Installation

### Local Installation
1. Clone or download this repository.
2. Open your terminal and navigate to the project directory (where `pyproject.toml` is located).
3. Install the package using pip:

```bash
pip install .
```
*(Tip: If you plan to modify or develop the code yourself, install it in editable mode by running `pip install -e .` instead).*

## Usage

You can use this package either straight from your terminal or by importing it into your own Python scripts.

### 1. Command Line Interface (CLI)

The package includes an interactive terminal script. It will prompt you for a word and the number of anagrams you wish to generate.

```bash
python -m anagramme
```

### 2. Python Module

You can import the core logic directly into your custom Python code.

```python
from anagramme import get_random_anagram, get_all_anagrams, count_possible_anagrams

# Example 1: Generate a specific number of random anagrams
anagrams = get_random_anagram("knowledge", 5)
print("Random anagrams:", anagrams) 
# Output: ['wkoegdlen', 'edlonwegk', 'gnkeedlow', 'ldewognek', 'edweoklgn']

# Example 2: Mathematically calculate total unique permutations
count = count_possible_anagrams("hello")
print(f"Total possible unique anagrams for 'hello': {count}") 
# Output: Total possible unique anagrams for 'hello': 60

# Example 3: Generate an exhaustive list of all anagrams
# Warning: Do not run this on very long words, as the list can grow factorially!
all_possible = get_all_anagrams("cat")
print("All anagrams of 'cat':", all_possible)
# Output: All anagrams of 'cat': ['cat', 'cta', 'act', 'atc', 'tca', 'tac']
```
