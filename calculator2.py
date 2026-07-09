from tkinter import *

# Creating the main window
root = Tk()
root.title("Calculator")
root.geometry("340x500")
root.configure(bg="black")


# For Display Screen
e = Entry(root, font=("Arial",25), bg="white", justify=RIGHT)
e.pack(fill=X, padx=10, pady=10, ipady=10)

# This function adds the button value to the display
def press(num):
    s = e.get()
    e.delete(0, END)
    e.insert(0, s + str(num))

def equal():
    try:
        ans = str(eval(e.get()))
        e.delete(0, END)
        e.insert(0, ans)
    except:
        e.delete(0, END)
        e.insert(0, "Error")

def clr():
    e.delete(0, END)

f = Frame(root, bg="black")
f.pack()

Button(f,text="7",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(7)).grid(row=0,column=0,padx=5,pady=5)
Button(f,text="8",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(8)).grid(row=0,column=1,padx=5,pady=5)
Button(f,text="9",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(9)).grid(row=0,column=2,padx=5,pady=5)
Button(f,text="/",width=6,height=2,bg="orange",font=("Arial",16),command=lambda:press("/")).grid(row=0,column=3,padx=5,pady=5)

Button(f,text="4",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(4)).grid(row=1,column=0,padx=5,pady=5)
Button(f,text="5",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(5)).grid(row=1,column=1,padx=5,pady=5)
Button(f,text="6",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(6)).grid(row=1,column=2,padx=5,pady=5)
Button(f,text="*",width=6,height=2,bg="orange",font=("Arial",16),command=lambda:press("*")).grid(row=1,column=3,padx=5,pady=5)

Button(f,text="1",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(1)).grid(row=2,column=0,padx=5,pady=5)
Button(f,text="2",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(2)).grid(row=2,column=1,padx=5,pady=5)
Button(f,text="3",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(3)).grid(row=2,column=2,padx=5,pady=5)
Button(f,text="-",width=6,height=2,bg="orange",font=("Arial",16),command=lambda:press("-")).grid(row=2,column=3,padx=5,pady=5)

Button(f,text="0",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(0)).grid(row=3,column=0,padx=5,pady=5)
Button(f,text=".",width=6,height=2,bg="gray20",fg="white",font=("Arial",16),command=lambda:press(".")).grid(row=3,column=1,padx=5,pady=5)
Button(f,text="=",width=6,height=2,bg="green",fg="white",font=("Arial",16),command=equal).grid(row=3,column=2,padx=5,pady=5)
Button(f,text="+",width=6,height=2,bg="orange",font=("Arial",16),command=lambda:press("+")).grid(row=3,column=3,padx=5,pady=5)

Button(root,text="Clear",bg="red",fg="white",font=("Arial",15),command=clr).pack(fill=X,padx=10,pady=10)

root.mainloop()