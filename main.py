import os
import tkinter as tk
from tkinter import filedialog
from src.preprocess import (
    is_pdf, is_docx, is_image,
    convert_pdf_to_images, convert_docx_to_images, preprocess_image
)
from src.pipeline import run_pipeline
from src.output_generator import save_outputs

# Hide main Tkinter root window
root = tk.Tk()
root.withdraw()

# Ask user to choose input file
file_path = filedialog.askopenfilename(
    title="Select an input file (PDF, DOCX, or Image)",
    filetypes=[("Supported files", "*.pdf *.docx *.png *.jpg *.jpeg")]
)

if not file_path:
    raise ValueError("❌ No file selected.")

# Step 1: Convert to images if needed
if is_pdf(file_path):
    image_paths = convert_pdf_to_images(file_path)
elif is_docx(file_path):
    image_paths = convert_docx_to_images(file_path)
elif is_image(file_path):
    image_paths = [file_path]
else:
    raise ValueError("❌ Unsupported file format")

# Step 2: Preprocess all images
os.makedirs("preprocessed", exist_ok=True)
preprocessed_paths = []
for img_path in image_paths:
    filename = os.path.basename(img_path)
    save_path = os.path.join("preprocessed", filename)
    preprocess_image(img_path, save_path)
    preprocessed_paths.append(save_path)

# Step 3: Run pipeline for each page and collect results
all_json_pages = []
all_md_pages = []
for i, pre_img in enumerate(preprocessed_paths, start=1):
    json_out, md_out = run_pipeline(pre_img, page_num=i)
    all_json_pages.append(json_out)
    all_md_pages.append(md_out)

# Step 4: Save combined results
os.makedirs("outputs", exist_ok=True)
save_outputs(
    all_json_pages,
    all_md_pages,
    json_path="outputs/final_output.json",
    md_path="outputs/final_output.md"
)

print("✅ Extraction complete! All pages saved in 'outputs/'")
