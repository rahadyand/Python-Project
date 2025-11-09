import tkinter as tk


# # Membuat function setelah label2
def on_click():
    label2.config(text=f'Halo {entry.get()}')

root = tk.Tk() # = Akar/ display utama
root.title('Basic Calculator')
root.geometry('400x300')

# # label
label = tk.Label(root, text='Masukkan Nama : ')

# .pack() = menempatkan Label
label.pack(pady=10)

# .grid()
# label.gird(column=0, row=0)

# .place()
# label.place(x=50, y=20)

# entry = menambah tempat untuk menginput
entry = tk.Entry(root)
entry.pack(pady=10)


# button = membuat action
button = tk.Button(root, text='Kirim', command=on_click)
button.pack(pady=10)


# label2
label2 = tk.Label(root, text='')
label2.pack(pady=10)

root.mainloop()




# # Kalkulator With Tkinter
def Jumlah():
    try:
        num1 = float(entry_angka1.get())
        num2 = float(entry_angka2.get())
        result = num1 + num2
        result_label.config(text=f'Hasil : {result}')
    except ValueError:
        result_label.config(text='Masukkan angka yang valid!')


root = tk.Tk()
root.title('Calculator Penjumlahan')
root.geometry('400x300')


# angka1
teks_angka1 = tk.Label(root, text='Angka 1 : ')
teks_angka1.place(x=50, y=20)
# teks_angka1.grid(column=0, row=0)

entry_angka1 = tk.Entry(root)
entry_angka1.place(x=110, y=20)
# entry_angka1.grid(column=1, row=0)


# angka 2
teks_angka2 = tk.Label(root, text='Angka 2 : ')
teks_angka2.place(x=50, y=40)
# teks_angka1.grid(column=0, row=0)

entry_angka2 = tk.Entry(root)
entry_angka2.place(x=110, y=40)
# entry_angka1.grid(column=1, row=0)


# Button hasil
button = tk.Button(root, text='Hasil', command=Jumlah)
button.place(x=110, y=60)


# Tempat hasilnya
result_label = tk.Label(root, text='')
result_label.place(x=50, y=80)

root.mainloop()