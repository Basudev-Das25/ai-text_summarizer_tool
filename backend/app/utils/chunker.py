#Split large text into smaller chunks

def split_text(text: str, max_words: int =200):
    """
    Split text into chunks based in word count

    why:
    - Model have token limits
    -Smaller chunks = better summaries
    """

    words =text.split()
    chunks = []

    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i:i+max_words])
        chunks.append(chunk)

    return chunks