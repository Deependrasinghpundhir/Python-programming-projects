import qrcode
from PIL import Image

# Define the data
data = "any url"

# Configure the QR Code properties
qr = qrcode.QRCode(
    version=1,                   # Controls size (1 to 40). 1 is 21x21 matrix.
    error_correction=qrcode.constants.ERROR_CORRECT_H, # H = ~30% damage recovery
    box_size=10,                 # Size of each square in pixels
    border=4,                    # Thickness of the border (minimum is 4)
)

# Add data and compile
qr.add_data(data)
qr.make(fit=True)

# Generate image with custom colors (e.g., navy blue text on a white background)
img = qr.make_image(fill_color="navy", back_color="white")

# Save the image
img.save("custom_qr.png")
print("Custom QR Code generated successfully!")
