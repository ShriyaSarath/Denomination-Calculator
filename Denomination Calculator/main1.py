from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Caculator")
root.geometry("600x400")
root.config(bg="lightblue")

img = Image.open("dollar bills stacks.webp").resize((250,250))
photo = ImageTk.PhotoImage(img)

Label(root, image = photo, bg="lightblue").pack(pady=10)

Label(
    root,
    text="Welcome to Denomination Calculator",
    bg="lightblue",
    font=("Arial",14)
    )

def topwin():
    top = Toplevel()
    top.title("Calculator")
    top.geometry("400x300")
    top.config(bg="lightgrey")

    Label(top,text="Enter Amount",bg = "lightgrey").pack(pady=5)

    entry = Entry(top)
    entry.pack()

    e1 = Entry(top)
    e2 = Entry(top)
    e3 = Entry(top)

    def calc():
        amnt = int(entry.get())

        n2000 = amnt // 2000
        amnt %= 2000

        n500 = amnt // 500
        amnt %= 500

        n100 = amnt // 100
        
        e1.delete(0, END)
        e2.delete(0,END)
        e3.delete(0,END)

        e1.insert(0, n2000)
        e2.insert(0, n500)
        e3.insert(0, n100)

    Button(top, text="Caculate", command=calc,
           bg="brown", fg="white").pack(pady=10)
    
    Label(top, text="2000   Notes", bg="lightgrey").pack()
    e1.pack()

    Label(top, text="500 Notes", bg="lightgrey").pack()
    e2.pack()

    Label(top, text="100 Notes", bg="lightgrey").pack()
    e3.pack()


Button(
    root,
    text="Start",
    command=topwin,
    bg="brown",
    fg="white"
).pack(pady=20)

root.mainloop()


