

import tkinter as tk

# 
calculation = ''
# print(eval(calculation)) # # eval = menghitung basic operation 'string'

def input_to_calculation(symbol):
    # append string dari calculation. simbol yng di tekan
    global calculation
    calculation += str (symbol)
    text_result.delete(1.0, 'end')
    text_result.insert(1.0, calculation)


def clear():
    global calculation
    calculation = ''
    text_result.delete(1.0, 'end')


def parenthesis_click():
    global calculation
    open_count = calculation.count('(')
    close_count = calculation.count(')')

    if open_count > close_count:
        calculation += ')'

    else:
        calculation += '('

    text_result.delete(1.0, 'end')
    text_result.insert(1.0, calculation)


def calculate():
    global calculation
    result = str(eval(calculation))
    text_result.delete(1.0, 'end')
    text_result.insert(1.0, result)



root = tk.Tk()
root.geometry('300x520')
root.title('Basic Calculator')

# text field
text_result = tk.Text(root, height=2, width=16, font=('Arial', 24))
text_result.grid(columnspan=5)

# # komponen button

# C
tombolc = tk.Button(root, text='c', width=5, height=3, font=('Arial', 14), command=clear)
tombolc.grid(row=2, column=1)

# ()
tombolkrng = tk.Button(root, text='()', width=5, height=3, font=('Arial', 14), command=parenthesis_click)
tombolkrng.grid(row=2, column=2)

# ^
tombolpngkt = tk.Button(root, text='^', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('**'))
tombolpngkt.grid(row=2, column=3)

# ÷
tombolbg = tk.Button(root, text='÷', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('/'))
tombolbg.grid(row=2, column=4)


# 1
tombol1 = tk.Button(root, text='1', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(1))
tombol1.grid(row=3, column=1)

# 2
tombol2 = tk.Button(root, text='2', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(2))
tombol2.grid(row=3, column=2)

# 3
tombol3 = tk.Button(root, text='3', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(3))
tombol3.grid(row=3, column=3)

# x
tombolx = tk.Button(root, text='x', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('*'))
tombolx.grid(row=3, column=4)


# 4
tombol4 = tk.Button(root, text='4', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(4))
tombol4.grid(row=4, column=1)

# 5
tombol5 = tk.Button(root, text='5', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(5))
tombol5.grid(row=4, column=2)

# 6
tombol6 = tk.Button(root, text='6', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(6))
tombol6.grid(row=4, column=3)

# -
tombolmin = tk.Button(root, text='-', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('-'))
tombolmin.grid(row=4, column=4)


# 7
tombol7 = tk.Button(root, text='7', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(7))
tombol7.grid(row=5, column=1)

# 8
tombol8 = tk.Button(root, text='8', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(8))
tombol8.grid(row=5, column=2)

# 9
tombol9 = tk.Button(root, text='9', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(9))
tombol9.grid(row=5, column=3)

# +
tombolplus = tk.Button(root, text='+', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('+'))
tombolplus.grid(row=5, column=4)


# 0
tombol0 = tk.Button(root, text='0', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation(0))
tombol0.grid(row=6, column=1)

# .
tombolttk = tk.Button(root, text='.', width=5, height=3, font=('Arial', 14), command=lambda: input_to_calculation('.'))
tombolttk.grid(row=6, column=2)

# =
tombolsd = tk.Button(root, text='=', width=12, height=3, font=('Arial', 14), command=calculate)
tombolsd.grid(row=6, column=3, columnspan=2)


root.mainloop()