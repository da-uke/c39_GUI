from tkinter import *
from datetime import date
root=Tk()
root.title("Dodgey application")
root.geometry("1000x600")
heading=Label(text="Dodgey application",fg="black",bg="white",height=2,width=20)
name=Label(text="Full name",fg="black",bg="white",height=2,width=20)
entry1=Entry()
def display():
    chick=entry1.get()
    greet=str("Hello "+chick+"\n"+"welcome to the application\n todays date is:"+str(date.today()))
    textbox.insert(END,greet)
textbox=Text(height=3,width=30)
btn=Button(text="Dodgey button",command=display)
heading.pack()
name.pack()
entry1.pack()
btn.pack()
textbox.pack()
root.mainloop()

