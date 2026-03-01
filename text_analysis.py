# text_analysis.py
# Calculates Flesch Index - structured with functions

def count_syllables(word):
    """Count syllables in a word."""
    word = word.lower()
    vowels = "aeiouy"
    count = 0
    prev_was_vowel = False
    
    for char in word:
        if char in vowels:
            if not prev_was_vowel:
                count = count + 1
            prev_was_vowel = True
        else:
            prev_was_vowel = False
    
    if word.endswith("e") and count > 1:
        count = count - 1
    
    if count == 0:
        count = 1
        
    return count


def get_words(text):
    """Split text into words."""
    return text.split()


def count_sentences(text):
    """Count sentences by punctuation."""
    count = 0
    for char in text:
        if char == "." or char == "!" or char == "?":
            count = count + 1
    if count == 0:
        count = 1
    return count


def analyze_file(file_path):
    """Analyze text file and print results."""
    # Check if file exists
    try:
        file = open(file_path, "r")
        text = file.read()
        file.close()
    except:
        print("Error: File not found or cannot be opened.")
        return
    
    words = get_words(text)
    word_count = len(words)
    sentence_count = count_sentences(text)
    
    syllable_count = 0
    for word in words:
        syllable_count = syllable_count + count_syllables(word)
    
    # Calculate Flesch Index
    if word_count == 0 or sentence_count == 0:
        print("Error: Cannot calculate - no words or sentences found.")
        return
    
    avg_words_per_sentence = word_count / sentence_count
    avg_syllables_per_word = syllable_count / word_count
    
    flesch_index = 206.835 - (1.015 * avg_words_per_sentence) - (84.6 * avg_syllables_per_word)
    
    print("File:", file_path)
    print("Syllables:", syllable_count)
    print("Words:", word_count)
    print("Sentences:", sentence_count)
    print("Flesch Index:", round(flesch_index, 2))


def main():
    """Main function."""
    file_name = input("Enter file name: ")
    analyze_file(file_name)


# Run main only if this file is executed directly
if __name__ == "__main__":
    main()