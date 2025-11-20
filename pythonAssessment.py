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
    else:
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
    
    count = 0
    for p in paragraphs:
        if p.strip():
            count += 1
    
    if count == 0:
        return 1
    return count

def count_sentences(str):
    """Counts the number of sentences in the given text."""
    if not str.strip():
        return 1
    
    # Split on sentence-ending punctuation
    sentences = re.split(r'[.!?]+', str)
    # Filter out empty strings and count
    count = len([s for s in sentences if s.strip()])
    
    return count if count > 0 else 1

if __name__ == "__main__":
    # Main program execution
    content = read_text_file("News Article for Python Assessment.txt")

    if content:
        # Store results in a list and print using a for loop
        results = [
            count_specific_word(content, "ACME"),
            identify_most_common_word(content),
            calculate_average_word_length(content),
            count_paragraphs(content),
            count_sentences(content)
        ]
        
        for result in results:
            print(result)
    else:
        print("No content to analyze.")