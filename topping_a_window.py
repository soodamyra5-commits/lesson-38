from tkinter import*
root = Tk()
root.geometry("400x400")
root.title("Topping a Window")

def topwin():
    top = Toplevel()
    top.geometry("200x200")
    top.title("Top Level")
    T2 = Label(top, text = "This is a Top Level Window", font = ("Arial", 12))
    T2.pack(pady=20)

    top.mainloop()
L = Label(root, text = "This is the Main Window", font = ("Arial", 12))
btn = Button(root, text = "Open Top Level Window", command = topwin)
L.pack()
btn.pack()
root.mainloop()

