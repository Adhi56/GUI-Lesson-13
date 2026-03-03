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
        otext = r.recognize_google(audio)
    except:
        otext = "Sorry could not recognise your voice"
    otext.delete(1.0,END)
    otext.insert(END,otext)

def save():
    f = asksaveasfile(defaultextension=".txt")
    if f:
        print(otext.get(1.0,END),file = f)
    else:
        messagebox.showinfo("Ouput Window","text is not saved")

frame = Frame(root)
frame.pack()

title = Label(frame, text = 'Voice Notepad')
title.grid(row=0,column = 1, padx = 20, pady = 20)

startrecbutton = Button(frame, text = 'Click on me \nto start recording', command = get_audio1)
startrecbutton.grid(row = 1, column = 0, padx = 20, pady = 20)

otext = Text(frame, height = 4, width = 40)
otext.grid(row = 1, column = 1, padx = 20, pady = 20)

savetextbutton = Button(frame, text = 'Save the text')
savetextbutton.grid(row = 1, column = 2, padx = 20,pady = 20, command = save)




root.mainloop()
