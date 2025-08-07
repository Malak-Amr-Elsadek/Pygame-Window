from tkinter import *
root = Tk()
root.title("Tkinter Basics")
root.geometry("300x200")

def data():
    print("Data sumbitted")

label = Label(root, text="Welcome to Tkinter!", font=("Arail", 12))
entry = Entry(root, width=20)
button = Button(root, text="Submit",command=data)

label.grid(row=0, column=0, columnspan=2, pady=5)
entry.grid(row=1, column=0, padx=5, pady=5)
button.grid(row=1, column=1, padx=5, pady=5)

root.mainloop()