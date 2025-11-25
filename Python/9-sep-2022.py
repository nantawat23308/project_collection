import tkinter as tk

app = tk.Tk()
app.title("first time")


def something(text):
    print(text)

b1 = tk.Button(text = "click me", command = lambda :something('something'))
b1.pack(side= tk.LEFT, fill=tk.BOTH , expand=True)
b2 = tk.Button(text = "This", command= lambda: something("Bruuu!!!"))
b2.pack(side= tk.LEFT, fill=tk.BOTH , expand=True)
label = tk.Label(text = 'hello world')

e1 = tk.Entry()


app.mainloop()
