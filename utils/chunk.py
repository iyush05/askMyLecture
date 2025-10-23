def chunk_text(text, chunk_size=500, overlap=50):
    """
    Splits text into chunks of `chunk_size` tokens with `overlap`.
    """
    words = text.split()  # split by whitespace
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap  # move start forward but keep overlap
    return chunks