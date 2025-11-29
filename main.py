import pyttsx3
import PyPDF2
book = open('oop.pdf', 'rb')
reader = PyPDF2.PdfReader(book)
pages = len(reader.pages)
page= reader.pages[8]
text = page.extract_text()
extractText = text.encode('utf-8')
friend = pyttsx3.init()
friend.say(extractText)
friend.runAndWait()
