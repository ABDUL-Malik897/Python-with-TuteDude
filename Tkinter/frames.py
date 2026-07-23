import tkinter as tk

from tkinter import ttk

window = tk.Tk()
window.title("My App")
window.minsize(width=400, height=400)

myFrame = ttk.Frame()
myFrame.pack(side="left", fill="both", expand=True)

label1 = tk.Label(myFrame,text="hello", bg="red")
label1.pack(side="top", fill="both", expand=True)

label2 = tk.Label(text="Hello hi" , bg="blue")
label2.pack(side="top", fill="both", expand=True)


label3 = tk.Label(text="Hi Wolrd" ,bg="green")
label3.pack(side="top", fill="both", expand=True)





window.mainloop()