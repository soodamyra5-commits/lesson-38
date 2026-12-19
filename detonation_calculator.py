from tkinter import *
from tkinter import messagebox
#from PIL import Image, ImageTk
root = Tk()
root.title("Denomomination Calculator")
root.geometry("650x400") 
root.configure(bg = "Yellow")
#upload = Image.open(r"C:\\Users\\user\\Desktop\\python course\\lesson 38\\app_img.jpg")
#upload = upload.resize((300, 300) )
#image = ImageTk.PhotoImage(upload)

#label = Label(root, image=image , bg = "Pink")
#label.place(x = 180, y = 100)
label1 = Label(root, text = "Hey user!! Welcome to the Denomination Calculator", font = ("Arial", 12), bg = "Yellow")
label1.place(x = 110, y = 340 , anchor = CENTER)
def msg():
    Messagebox = messagebox.showinfo("ALERT!!", "This is a Denomination Calculator App. You can calculate the number of notes for a given amount in this app. Enjoy!!")
    if Messagebox == "ok":
        topwin()
button1 = Button(root, text = "LETS GET STARTED!!!", font = ("Arial", 12), command = msg)
button1.place  (x = 260, y = 360 )
def topwin():
    top = Toplevel()
    top.title
    top.config(bg = "Red")
    top.geometry("600x350")
    label = Label(top, text = "ENTER TOTAL AMOUNT", font = ("Arial", 12), bg = "Red")
    entry = Entry(top)
    lbl1 = Label(top, text = "Here are the number of notes for each denomination", font = ("Arial", 12), bg = "Red")
    l1 = Label(top, text = "2000", font = ("Arial", 12), bg = "Pink")
    l2 = Label(top, text = "500", font = ("Arial", 12), bg = "Pink")
    l3 = Label(top, text = "100", font = ("Arial", 12), bg = "Blue")
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    def calculator():
        try:
            amount = int(entry.get())
            note_2000 = amount // 2000
            amount = amount % 2000
            note_500 = amount // 500
            amount = amount % 500
            note_100 = amount // 100
            amount = amount % 100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note_2000))
            t2.insert(END, str(note_500))
            t3.insert(END, str(note_100))
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer amount.")
    button2 = Button(top, text = "CALCULATE", font = ("Arial", 12), command = calculator)
    label.place(x = 230, y = 50)
    entry.place(x= 230 , y = 80 )
    lbl1.place  (x = 140 , y = 170)
    button2.place(x = 250 , y = 120 )
    l1.place(x = 180 , y = 200 )
    t1.place(x = 250 , y = 200 )
    l2.place(x = 180 , y = 230 )
    t2.place(x = 250 , y = 230 )
    l3.place(x = 180 , y = 260 )
    t3.place(x = 250 , y = 260 )
    

    top.mainloop()
   



    print("This is a Top Level Window")
root.mainloop()


