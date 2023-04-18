import string
import random
#pip install Pillow
from PIL import Image, ImageDraw, ImageFont









# initializing size of string
N = 4

# generating random strings
targetText = ''.join(random.choices(string.ascii_uppercase+string.ascii_lowercase+string.digits, k=N))








#converting Text to image 
def render_text_as_image(text):
    # Create a blank image with a white background
    img = Image.new('RGB', (150,75), color='white')

    # Create a ImageDraw object to draw on the image
    draw = ImageDraw.Draw(img)

    # Choose a font and specify its size
    font = ImageFont.truetype('arial.ttf', 36)

    # Draw the text on the image
    draw.text((10, 10), text, fill='black', font=font)

    return img

# Render the text "HELLO" as an image
img = render_text_as_image(targetText)

# Display the image
img.show()

# initializing size of string
N = 7
 
# generating random strings
res = ''.join(random.choices(string.ascii_uppercase +string.ascii_lowercase+
                             string.digits, k=N))
 
#var for random filename of img
filename = str(res)

# to save image
img.save(f'D:/Documents/4_Projects/2_Uploaded_in_github/Human-OR-Robot-Identification-Via-CAPTCHA(python)/Phase1-Letters&Numbers/{filename}.jpg')







#now check the user is giving right captcha or not
secret_word=targetText
guess=" "
guess_count=0
guess_limit=3
out_of_guess=False

while(guess!=secret_word)and not(out_of_guess):
    if guess_count<guess_limit:
        guess=input("Enter your guess: ")
        guess_count+=1  
    else:
        out_of_guess=True

if out_of_guess:
    print("You are out of guess.You are a losser.")
else:
    print("Okayyy! Now you may be proccesed.")