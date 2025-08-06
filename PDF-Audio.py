import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

# Initialize the speech engine
player = pyttsx3.init()

# Set speaking rate (200 words per minute is the default speed set)
player.setProperty('rate', 200)  # Lower is slower

# Set Voice to either (Male/Female)
voices = player.getProperty('voices')

# voices[0] = male | voices[1] = female
player.setProperty('voice', voices[1].id)  # Change to 0 or 1 to switch voices

book = askopenfilename()
pdfreader = PyPDF2.PdfReader(book)
pages = len(pdfreader.pages)

for num in range(0, pages):
    page = pdfreader.pages[num]
    text = page.extract_text()
    if text:
        player.say(text)
        player.runAndWait()
