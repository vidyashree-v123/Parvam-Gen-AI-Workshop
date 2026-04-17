import re
from collections import Counter

def summarize_text(text):
    # Split text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    
    # Tokenize all words in the text (lowercase)
    words = re.findall(r'\b\w+\b', text.lower())
    
    # Count word frequencies
    word_freq = Counter(words)
    
    # Score each sentence
    sentence_scores = {}
    for sentence in sentences:
        sentence_words = re.findall(r'\b\w+\b', sentence.lower())
        score = sum(word_freq[word] for word in sentence_words)
        sentence_scores[sentence] = score
    
    # Find the sentence with the highest score
    if sentence_scores:
        best_sentence = max(sentence_scores, key=sentence_scores.get)
        return best_sentence
    else:
        return "No sentences found."

# Example usage
if __name__ == "__main__":
    sample_text = """
    Natural language processing is a field of AI. It helps computers understand human language. Machine learning is key to NLP. Deep learning models like transformers are popular. Text summarization extracts important information.
    """
    summary = summarize_text(sample_text)
    print("Summary:", summary)