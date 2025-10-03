from tkinter import *
from tkinter import font  # Font module import karein

def click(event):
    global scvalue
    text = event.widget.cget("text")
    print(text)
    if text == "=":
        try:
            result = eval(scvalue.get())
            scvalue.set(result)
        except:
            scvalue.set("Error")
    elif text == "C":
        scvalue.set("")
    else:
        scvalue.set(scvalue.get() + text)
                
root= Tk()
root.geometry("320x420")
root.title("Calculator")
root.iconphoto(False, PhotoImage(file="calculator.png"))

big_font = font.Font(
    family="Helvetica",
    size=56,  # <-- TEXT KA SIZE
    weight="bold"
)


scvalue = StringVar()
scvalue.set("")
screen = Entry(root, textvar=scvalue, font="sarif 10 bold") 
screen.pack(fill=X, ipady=10, padx=10, pady=10)

f = Frame(root, bg="#a69f9f")
b = Button(f, text="%", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="CE", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="C", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="/", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

f.pack()

f = Frame(root, bg="#a69f9f")
b = Button(f, text="7", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="8", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="9", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="*", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

f.pack()


f = Frame(root, bg="#a69f9f")
b = Button(f, text="4", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="5", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="6", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="-", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

f.pack()


f = Frame(root, bg="#a69f9f")
b = Button(f, text="1", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="2", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="3", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="+", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

f.pack()

f = Frame(root, bg="#a69f9f")
b = Button(f, text="0", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text=".", width=5, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=2, pady=2)
b.bind("<Button-1>", click)

b = Button(f, text="=", width=11, height=2, font="Arial 15 bold")
b.pack(side=LEFT, padx=3, pady=2)
b.bind("<Button-1>", click)

f.pack()


root.mainloop()