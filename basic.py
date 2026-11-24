import tkinter as tk
root = tk.Tk(className="Test", baseName="Calc")
root.title("Calculator")
root.geometry("600x400")
display = tk.Entry(root, justify="right", font=("Arial", 20))
display.pack(fill='x',padx=10,pady=10)

def button_click(value):
    if value == "C":
        display.delete(0, tk.END)

    elif value == "=":
        try:
            result = eval(display.get())
            display.delete(0, tk.END)
            display.insert(0, str(result))
        except Exception:
            display.delete(0, tk.END)
            display.insert(0, "Error")

    else:
        display.insert(tk.END, value)




buttons = [
    '1', '2', '3', '+',
    '4', '5', '6', '-',
    '7', '8', '9', '*',
    'C', '0', '=', '/'
]


frame = tk.Frame(root)
frame.pack()
for i in range(4):
    for j in range(4):
        index = i*4+j
        value = buttons[index]

        if(index !=14):
            btn = tk.Button(frame, text=value, command=lambda x=value: button_click(x), width=5, height=2)
        else:
            btn = tk.Button(frame, text = value, command=lambda x=value: button_click(x), width=8,height=2)
        btn.grid(row=i,column=j)


root.mainloop()