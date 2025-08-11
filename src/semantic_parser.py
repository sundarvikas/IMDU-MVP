def classify_semantic(text, block_type, bbox):
    text = text.strip()
    if not text:
        return "unknown"

    # Normalize case for more robust matching
    lower_block_type = block_type.lower()

    # Direct type mapping from layout detection
    if lower_block_type in {"title", "heading"}:
        return "heading"
    if lower_block_type == "list":
        return "list_item"
    if lower_block_type == "table":
        return "table"
    if lower_block_type == "figure":
        return "image_caption"
    if "handwritten" in lower_block_type:
        return "handwritten_paragraph"

    # Heuristic rules
    words = text.split()
    if len(words) <= 12 and text.upper() == text:
        return "header"
    if len(words) <= 15 and any(w.istitle() for w in words):
        return "subheading"
    if len(text) > 40:
        return "paragraph"

    return "text"
