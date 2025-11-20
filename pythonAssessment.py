import re
from collections import Counter
from pathlib import Path

def read_text_file(file_path):
    """Reads a text file and returns its content as a string."""
    f = None
    try:
        f = open(file_path, 'r', encoding='utf-8')
        content = f.read()
    
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        content = ""
    
    except Exception as e:
        print(f"An error occurred: {e}")
        content = ""
    
    finally:
        if f:
            f.close()
    return content

def count_specific_word(str, word):
    """Counts the occurrences of a specific word in the given text."""
    words = re.findall(r'\b' + re.escape(word) + r'\b', str, flags=re.IGNORECASE)
    if len(words) == 0:
        return 0
    return len(words)

def identify_most_common_word(str):
    """Identifies the most common word in the given text."""
    words = re.findall(r'\b\w+\b', str.lower())
    if not words:
        return None
    word_counts = Counter(words)
    most_common_word = word_counts.most_common(1)[0][0]
    return most_common_word

def calculate_average_word_length(str):
    """Calculates the average word length in the given text."""
    words = re.findall(r'\b\w+\b', str)
    if not words:
        return 0
    
    total_length = 0
    i = 0
    while i < len(words):
        total_length += len(words[i])
        i += 1
    
    average_length = total_length / len(words)
    return average_length

def count_paragraphs(str):
    """Counts the number of paragraphs in the given text."""
    paragraphs = re.split(r'\n\s*\n', str.strip())
    stripped_paragraphs = len([p for p in paragraphs if p.strip()])
    if stripped_paragraphs == 0:
        return 1
    return stripped_paragraphs

def count_sentences(str):
    """Counts the number of sentences in the given text."""
    # Split on sentence-ending punctuation followed by space and capital letter or quote
    sentences = re.split(r'[.!?](?=\s+[A-Z"\'])', str)
    count = len([s for s in sentences if s.strip()])
    
    # Add 1 if text ends with sentence-ending punctuation (for the final sentence)
    if str.rstrip() and str.rstrip()[-1] in '.!?':
        count += 1
    
    if count == 0:
        return 1
    return count