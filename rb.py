from rembg import remove
from PIL import Image

# Load input image
input_path = "input.jpg"
output_path = "output.png"

input_image = Image.open(input_path)

# Remove background
output_image = remove(input_image)

# Save output (PNG supports transparency)
output_image.save(output_path)

print("Background removed successfully!")