import tkinter as tk
reset_display = False

def click(event):
    global reset_display

    # get the current value from entry widget
    current = entry.get()
    button_text = event.widget["text"]

    if button_text == "C":
        # clear the entry widget
        entry.delete(0,tk.END)
        entry.insert(tk.END,"0")
        reset_display = False

    elif button_text == "=":
        try:
            expression = current.replace("%","/100") # to handle percentage operator
            result = eval(expression)
            entry.delete(0,tk.END)
            entry.insert(tk.END,str(result))
            reset_display = True
        except:
            entry.delete(0,tk.END)
            entry.insert(tk.END,"Error")
            reset_display = True

    else:
        if reset_display:
            entry.delete(0,tk.END)
            current = ""
            reset_display = False

        if current == "0":
            current = ""

        # Avoid 2 consecutive operators
        operators = "+-*/%"

        if current and current[-1] in operators and button_text in operators:
            current = current[:-1]

        # avoid starting an expression with certain operators
        if current == "" and button_text in "*/%":
            return
        
        # finally update the entry widget
        entry.delete(0,tk.END)
        entry.insert(tk.END,current + button_text)

root = tk.Tk() #main window
root.title("simple calculator") 
root.geometry("300x400")
root.resizable(False,False) #maximize not allowed
root.configure(bg="#F0F0F0")

# entry widget
entry = tk.Entry(root, width=15, font=('Arial', 24), justify = "right", bg = "#b6f2e9")
entry.pack(pady=10) #vertical padding 

#button frame
btnFrame = tk.Frame(root)
btnFrame.pack(padx=10,pady=10) #horizontal + vertical padding

#calculator buttons - 2D list 
buttons = [['C','(',')','/'],
           ['7','8','9','*'],
           ['4','5','6','-'],
           ['1','2','3','+'],
           ['.','0','%','=']]

for i in range(len(buttons)):
    for j in range(len(buttons[i])):
        btn = tk.Button(btnFrame, text=buttons[i][j], width=3,height = 1, font=('arial',16))
        # grid layout for buttons
        btn.grid(row=i,column=j,padx=10,pady=10)
        # bind click event to buttons
        btn.bind('<Button-1>',click) 

# run the program
root.mainloop()
