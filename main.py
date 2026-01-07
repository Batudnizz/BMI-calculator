from tkinter import *


def calculate_bmi():
    try:

        weight = float(weight_entry.get())
        height = float(height_entry.get()) / 100


        bmi = weight / (height ** 2)


        result_string = f"BMI: {round(bmi, 2)}\n"
        if bmi < 18.5:
            result_string += "Status: Underweight"
        elif 18.5 <= bmi < 25:
            result_string += "Status: Normal"
        elif 25 <= bmi < 30:
            result_string += "Status: Overweight"
        else:
            result_string += "Status: Obese"

        result_label.config(text=result_string, fg="blue")

    except ValueError:

        result_label.config(text="Please enter valid numbers!", fg="red")



window = Tk()
window.title("BMI Calculator")
window.minsize(width=300, height=300)
window.config(padx=20, pady=20)


Label(text="Enter Your Weight (kg)").pack()
weight_entry = Entry(width=10)
weight_entry.pack()


Label(text="Enter Your Height (cm)").pack()
height_entry = Entry(width=10)
height_entry.pack()


calculate_button = Button(text="Calculate", command=calculate_bmi)
calculate_button.pack(pady=10)


result_label = Label(text="")
result_label.pack()

window.mainloop()