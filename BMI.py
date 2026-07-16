from tkinter import *
# from tkinter import messagebox

window = Tk()
window.title("BMI Calculator")
window.geometry("300x250")
window.configure(background="light gray")

my_font = ("Arial", 10, "normal")

def click_button():
    error_message.config(text="")
    result_label.config(text="")

    weight_str = entry_1.get()
    height_str = entry_2.get()

    if weight_str == "" or height_str == "":
        error_message.config(text="Please enter a weight and height!!")
        return

    try:
        weight = float(weight_str)
        height = int(height_str) / 100
    except ValueError:
        error_message.config(text="Please enter a number!!")
        return   # hata olursa fonksiyonu durdurur
        # messagebox.showerror("Error", "Enter a numeric value")
    result = 0
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        result = f"Your BMI is: {bmi:.2f} You are Weak weight"
    elif 18.5 <= bmi <= 24.9:
        result = f"Your BMI is: {bmi:.2f} You are Normal weight"
    elif 25 <= bmi <= 29.9:
        result = f"Your BMI is: {bmi:.2f} You are overweight"
    elif 30 <= bmi <= 34.9:
        result = f"Your BMI is: {bmi:.2f} You are Grade 1 obesity"
    elif 35 <= bmi <= 39.9:
        result = f"Your BMI is: {bmi:.2f} You are Grade 2 obesity"
    elif bmi >= 40:
        result = f"Your BMI is: {bmi:.2f} You are Grade 3 obesity"

    result_label.config(text=result)


# label1
label_1 = Label(text="Enter your weight (kg)", fg="black",bg="light gray" ,font= my_font)
label_1.pack(pady=(20,5))    # --> böyle yaparsak üstten 20 piksel alttan 5 piksel boşluk bırakır

# entry1
entry_1 = Entry(width=15)
entry_1.pack()

#label2
label_2 = Label(text="Enter your height (cm)", fg="black",bg= "light gray",font= my_font)
label_2.pack(pady=(15,5))

# entry2
entry_2 = Entry(width=15)
entry_2.pack()

# button
button = Button(text= "Calculate", fg="black",bg= "white",font= my_font,command=click_button)
button.pack(pady=(15,1))

# result label
result_label = Label(text="", font=my_font, bg="light gray")
result_label.pack(pady=(1,0))

#message
error_message = Label(text="", font=my_font, bg="light gray")
error_message.pack()

window.mainloop()