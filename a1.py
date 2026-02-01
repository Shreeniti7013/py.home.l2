#Import necessary libraries
from tkinter import *

#Create window
window= Tk()
window.title("Event Handler")
window.geometry("100x100")
                
#Event handler for keypress
def handle_keypress(event):
    """ print the character associated to the key pressed"""
    print(event.char)

#Blind keypress event to handle_keypress()
window.bind("<Key>",handle_keypress)

#Eventhandler for button click
def handle_click(event):
    print("\n button was clicked!")

button=Button(text="Click me!")
button.pack()

#Bind click event to handle_click()
button.bind("<Button-1>",handle_click)

#Start the GUI event loop
window.mainloop()