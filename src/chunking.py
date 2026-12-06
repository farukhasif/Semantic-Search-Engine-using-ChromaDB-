def recursive_split(text, chunk_size=300, separators=None):
    """Split text into smaller chunks."""

    if separators is None:
        separators = ["\n\n", "\n", " "]

    text = text.strip()

    if not text:
        return []

    if len(text) <= chunk_size:
        return [text]

    for sep in separators:
        if sep in text:
            parts = text.split(sep)
            break
    else:
        return [
            text[i:i + chunk_size]
            for i in range(0, len(text), chunk_size)
        ]

    remaining = separators[separators.index(sep) + 1:]
    chunks = []
    current = ""

    for part in parts:
        candidate = current + (sep if current else "") + part

        if len(candidate) <= chunk_size:
            current = candidate
        else:
            if current.strip():
                chunks.append(current.strip())

            if len(part) > chunk_size:
                chunks.extend(
                    recursive_split(
                        part,
                        chunk_size,
                        remaining or [" "]
                    )
                )
                current = ""
            else:
                current = part

    if current.strip():
        chunks.append(current.strip())

    return chunks
