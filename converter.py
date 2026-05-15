from tkinter import *
from tkinter.ttk import Combobox
from tkinter import messagebox


conversion_formulas = {
    "Kilograms to Lbs": 2.20,
    "Lbs to Kilograms": 0.45,
    "Km/h to Mph": 0.621,
    "Mph to Km/h": 1.6}

def convert_unit():
    from_entry = from_box.get()
    to_entry = to_box.get()
    typed_value = value_entry.get()
    try:
        if from_entry == to_entry:
            value.config(text=f"- {typed_value} {to_entry}")
        else:
            converted_value = float(typed_value) * conversion_formulas[f"{from_entry} to {to_entry}"]
            value.config(text=f"- {round(converted_value, 2)} {to_entry}")

    except KeyError:
        messagebox.showerror("Converter", "Sorry you can't do that! Try other units...")
    except ValueError:
        messagebox.showerror("Converter","Invalid Format!")

def switch_units():
    current_value = from_box.get()
    from_box.set(to_box.get())
    to_box.set(current_value)


window = Tk()

window.title("Unit Converter")
window.geometry("400x400")
window.resizable(False, False)

ktl = StringVar()
mphtkh = StringVar()

from_text = Label(window, width=8, fg='black',text='From',)
from_text.place(x=10, y=50)

from_box = Combobox(window, width=20, height=1, state='readonly', textvariable=ktl)
from_box['values'] = ["Kilograms", "Lbs", "Mph", "Km/h"]
from_box.config()
from_box.place(x=20, y=100)


value_entry = Entry(window, width=15, fg='black', relief='solid', highlightthickness=2)
value_entry.place(x=200, y=100)

to_box = Combobox(window, width=20, height=1, textvariable=mphtkh, state='readonly')
to_box["values"] = ["Mph", "Km/h", "Kilograms", "Lbs"]
to_box.place(x=20, y=260)

to_text = Label(window, width=8, fg='black',text='To ',)
to_text.place(x=10, y=215)

value = Label(window, width=15, fg='black',text='- ',)
value.place(x=185, y=260)


convert_button = Button(window,text='Convert', width=15, height=2, fg='black', bg='white', highlightthickness=2, relief='solid', command=convert_unit)
convert_button.place(x=200, y=320)

reset_button = Button(window,text='Switch', width=15, height=2, fg='black', bg='white', highlightthickness=2, relief='solid', command=switch_units)
reset_button.place(x=50, y=320)


window.mainloop()