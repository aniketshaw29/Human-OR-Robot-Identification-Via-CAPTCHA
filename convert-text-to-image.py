#pip install Pillow
from PIL import Image, ImageDraw, ImageFont

def render_text_as_image(text):
    # Create a blank image with a white background
    img = Image.new('RGB', (200, 50), color='white')

    # Create a ImageDraw object to draw on the image
    draw = ImageDraw.Draw(img)

    # Choose a font and specify its size
    font = ImageFont.truetype('arial.ttf', 36)

    # Draw the text on the image
    draw.text((10, 10), text, fill='black', font=font)

    return img

# Render the text "HELLO" as an image
img = render_text_as_image("aniket29")

# Display the image
img.show()

# to save image
img.save('text.png')

# later to open image
# img = Image.open('text.png')

