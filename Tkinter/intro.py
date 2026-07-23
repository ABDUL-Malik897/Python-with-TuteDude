import tkinter as tk
import tkinter.font
from tkinter import ttk


window = tk.Tk()

window.title("My App")
window.minsize(width=400, height=300)
custom_font = tk.font.Font(family="Times New Roman", size=15, slant= "italic")


label = ttk.Label(text="Hello World!!\n\n\n\n Have good day" , font=custom_font, padding=20)
label.pack() # imp
# label.config(font=("Courier New", 25,"underline"))

# label["text"] = "have a nice day"

label.config(text="My new App")



### INPUT

user_input = ttk.Entry(width=40)
user_input.pack(pady=20)
# print(user_input.get())





### BUTTONS
counter = 0
def function_btn():
    global counter
    counter += 1
    label.config(text=f"thanks for clicking ,{counter, user_input.get()}")

button = ttk.Button(text="Click", command=function_btn)
button.pack()


quit_btn = ttk.Button(text="quit", command=window.destroy)
quit_btn.pack(pady=10)

text = tk.Text(height=5, width=25)
text.pack()

text.focus()
text.insert("1.0", "Enter your content")  # placeholder

# text["state"] = "disabled"
# def enable_text():
#     text["state"] = "normal"

sep = ttk.Separator(orient="horizontal")
sep.pack(fill="x", pady=20)


# enable_btn = ttk.Button(text="enable", command=enable_text)
# enable_btn.pack()
def textFunc() :
    text_data = text.get("1.0", "end")
    print(text_data)

text_btn = tk.Button(text="Print" , command=textFunc)
text_btn.pack()

# ck_op = tk.IntVar()
ck_op = tk.StringVar()

def ck_op_task():
    print(ck_op.get())


ck = tk.Checkbutton(text="Agree with TMs", variable=ck_op , command=ck_op_task, # onvalue="yes" , offvalue="no #
                                )
ck.pack()

def radiovalue() :
    print(rv.get())



rv = tk.StringVar()
radio1 = ttk.Radiobutton(text="male", variable=rv , value="male", command=radiovalue)
radio2 = ttk.Radiobutton(text="female", variable=rv , value="female" ,command=radiovalue)
radio2.pack()
radio1.pack()


### ComboBox (select - option)
comb = tk.StringVar()


combo = ttk.Combobox(textvariable=comb ,values=("q","w","e"))

combo["state"] = "readonly"
combo.pack()

def combovalue() :
    print(comb.get())

combo.bind("<<ComboboxSelected>>",combovalue)

# Listbox

food = ("Pizza", "Burger" , "Garlic bread", "Nachos")

fav_food = tk.StringVar(value=food)

food_List = tk.Listbox(listvariable=fav_food, height=5, selectmode="extended")
food_List.pack()

def fav_food_get(event) :
    food_indices = food_List.curselection()
    for i in food_indices:
        print(food_List.get(i))

food_List.bind("<<ListboxSelect>>", fav_food_get)


# Spinbox
countering = tk.IntVar(value=10)

def get_spin_box():
    print(f"Current spinbox value : {spin_box.get()}")


spin_box = ttk.Spinbox(values=(1,2,3,5,6,7,8,9,0), textvariable=countering, wrap=True, command=get_spin_box)
spin_box.pack()

print(f"Inital value{spin_box.get()}")



window.mainloop() #imp (screen remains on)