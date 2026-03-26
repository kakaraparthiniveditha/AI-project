import pytesseract
from PIL import Image

# If needed, specify Tesseract path (Windows example)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img = Image.open("image.png")

# Extract text
text = pytesseract.image_to_string(img)

print("Extracted Text:")
print(text)