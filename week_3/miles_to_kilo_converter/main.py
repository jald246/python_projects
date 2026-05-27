from tkinter import *

def miles_to_kilo():
    miles = float(miles_input.get())
    km = miles * 1.609
    kilometers_result_label.config(text=f"{km}")

window = Tk()
window.title("Miles to Kilometers Converter")
window.config(padx=20, pady=20)


miles_input = Entry(width=7)
miles_input.grid(row=0, column=1)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=3, column=0)

kilometers_result_label = Label(text="0")
kilometers_result_label.grid(row=3, column=1)

kilometers_label = Label(text="K")
kilometers_label.grid(row=3, column=4)

calculate_button = Button(text="Calculate", command=miles_to_kilo)
calculate_button.grid(row=4, column=1)





window.mainloop()