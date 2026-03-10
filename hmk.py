from tkinter import *
import speech_recognition as sr
from tkinter.ttk import *

root = Tk()
root.title("Voice Colors")
root.geometry("400x200")
root.config(bg='white')

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak a colour")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        root.config(bg=text)
    except:
        print("Could not recognise or not a valid colour")

frame = Frame(root)
frame.pack()

label = Label(frame, text="Say a color name (Red, Blue, Green...)")
label.grid(row=0, column=0, padx=20, pady=20)

button = Button(frame, text="Listen", command=listen)
button.grid(row=1, column=0, padx=20, pady=20)

root.mainloop()