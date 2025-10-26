import tkinter
from tkinter import *

window=Tk()
window.title("BMI Calculator")
window.minsize(250,250)
window.config(padx=20,pady=20)


def bmi_calculator():
    my_weight = weight_entry.get()
    my_height = height_entry.get()

    if my_weight == "" or my_height== "" :
        result_label.config(text="Enter both weight and height!")
    else:
        try:
            height=float(my_height) / 100
            bmi=float(my_weight) / (height ** 2)
            result_string = write_result(bmi)
            result_label.config(text=result_string)
        except:
            result_label.config(text="Enter a valid number!")


weight_label = Label(text='Weight(kg)', font=('calibre', 10, 'bold'))
weight_label.config(pady=10)
weight_label.pack()

# creating a entry for input
# name using widget Entry
weight_entry =Entry(width=10,font=('calibre', 10, 'normal'))
weight_entry.pack()

# creating a label for password
height_label =Label(text='Height(cm)', font=('calibre', 10, 'bold'))
height_label.config(pady=10)
height_label.pack()

# creating a entry for password
height_entry =Entry(width=10,font=('calibre', 10, 'normal'))
height_label.config(pady=10)
height_entry.pack()

calculate_button=Button(text="Calculate",command=bmi_calculator)
calculate_button.pack()

result_label=Label()
result_label.pack()

def write_result(bmi):
    result_string=f"Your BMI is {bmi:.2f}.You are "
    if bmi <= 16:
        result_string += "severely thin!"
    elif 16 < bmi <= 17:
        result_string += "moderately thin!"
    elif 17 < bmi <=18.5:
        result_string += "mild thin!"
    elif 18.5 < bmi <= 25:
        result_string += "normal"
    elif 25 < bmi <=30:
        result_string += "overweight"
    elif 30 < bmi <=35:
        result_string += "obese class 1"
    elif 35 < bmi <=40:
        result_string += "obese class 2"
    else:
        result_string += "obese class 3"
    return result_string


window.mainloop()