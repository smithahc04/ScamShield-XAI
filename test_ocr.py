from analysis_engine.ocr_engine import extract_text

image = "uploads/test.png"

text = extract_text(image)

print(text)