import json
import os

def generate_output(blocks, page_num=1):
    """
    Create JSON and Markdown output for a single page.
    """
    json_output = {"page": page_num, "blocks": blocks}

    md_output = f"## Page {page_num}\n\n"
    for block in blocks:
        btype = block["semantic"]
        text = block["text"]

        if btype == "heading":
            md_output += f"### {text}\n\n"
        elif btype == "table":
            md_output += f"```\n{text}\n```\n\n"
        elif btype == "list_item":
            md_output += f"- {text}\n"
        elif btype == "paragraph":
            md_output += f"{text}\n\n"
        else:
            md_output += f"**{btype.title()}**: {text}\n\n"

    return json_output, md_output


def save_outputs(all_json_pages, all_md_pages, json_path, md_path):
    """
    Save multi-page JSON and Markdown outputs.
    """
    os.makedirs(os.path.dirname(json_path), exist_ok=True)
    os.makedirs(os.path.dirname(md_path), exist_ok=True)

    # Wrap JSON in a top-level "pages" key
    final_json = {"pages": all_json_pages}

    # Save JSON
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(final_json, f, indent=2, ensure_ascii=False)

    # Save Markdown
    final_md = "\n".join(all_md_pages)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(final_md)
