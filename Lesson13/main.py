from tkinter import *
import speech_recognition as sr
from tkinter.ttk import *
from tkinter import messagebox
from tkinter.filedialog import *

root = Tk()
root.config(background='white')
root.title("Speech to Text")
root.geometry("600x400")

def get_audio1():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Speak')
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
    except:
        text = "Sorry could not recognise your voice"
    text.delete(1.0,END)
    text.insert(END,text)

def save():
    f = asksaveasfile(defaultextension=".txt")
    if f:
        print(text.get(1.0,END),file = f)
    else:
        messagebox.showinfo("Ouput Window","text is not saved")

frame = Frame(root)
frame.pack()

title = Label(frame, text = 'Voice Notepad')
title.grid(row=0,column = 1, padx = 20, pady = 20)

startrecbutton = Button(frame, text = 'Click on me \nto start recording', command = get_audio1)
startrecbutton.grid(row = 1, column = 0, padx = 20, pady = 20)

text = Text(frame, height = 4, width = 40)
text.grid(row = 1, column = 1, padx = 20, pady = 20)

savetextbutton = Button(frame, text = 'Save the text')
savetextbutton.grid(row = 1, column = 2, padx = 20,pady = 20)




root.mainloop()