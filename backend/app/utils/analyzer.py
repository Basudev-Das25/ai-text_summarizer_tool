# Analyze input text to guide model selection
def analyze_text(text: str):
    """
    Analyze text characteristics

    Returns:
        dict: features like length, complexity
    """

    word_count = len(text.split())

    #Simple complexity heuristic
    avg_word_length = sum(len(word) for word in text.split()) / max(word_count,1)

    return {
        "word_count": word_count,
        "avg_word_length": avg_word_length
    }