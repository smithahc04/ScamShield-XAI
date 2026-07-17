import easyocr

# Load OCR model once
reader = easyocr.Reader(['en'], gpu=False)


def extract_text(image_path):
    """
    Extract text from image using OCR
    """

    result = reader.readtext(image_path)

    extracted_text = ""

    for item in result:
        extracted_text += item[1] + " "

    return extracted_text.strip()