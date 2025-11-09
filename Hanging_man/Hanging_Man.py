# # # Project HangingMan
import bahan as b
import random

# print judul
print(b.title)

# print aturan
print('''Aturan Permainan :
1. Selamatkan 'Budi' dengan cara menjawab 1 pertanyaan dengan benar!
2. Budi Hanya memiliki 6 nyawa!
3. 1 Kesalahan akan mengurangi 1 nyawa Budi!
''')
# input y/n
question = input('Nyawa Budi ada dikakimu jawablah pertanyaan berikut ini untuk menyelamatkannya, apakah Kamu siap? (y/n)? ').lower()

# jika siap
if question == 'y':
    # buka semua pertanyaan dan jawaban
    pertanyaan = open(r"Python-Project\Hanging_man\pertanyaan.txt", "r")
    list_pertanyaan = pertanyaan.readlines()
    jawaban = open(r"Python-Project\Hanging_man\jawaban.txt", "r")
    list_jawaban = jawaban.readlines()

    # looping sebanyak jumlah nyawa Budi
    for i in range(0, 6):

        # print hangman dari bahan sesuai dengan jumlah kalah dan jumlah menang
        print(b.hangman[i])

        # pilih pertanyaan random
        choose = random.randint(0, 99)

        # print pertanyaan
        print(f'Pertanyaan : {list_pertanyaan[choose]}', end='')

        # minta user untuk jawab
        user_aswr = input('Jawabanmu = ').strip().lower() # strip = agar menghilangkan spasi

        # cek jawaban user apakah benar atau salah
        if user_aswr== (list_jawaban[choose]).strip().lower():

            # jika benar print congrats
            print(b.congrats)
            print('Jawaban Benar')
            break

        # cek apabila nyawa Budi sudah habis atau belum
        elif i == 5:
            print(b.rose)
            print('Kamu gagal menyelamatkan Budi!')
            
    # tutup file
    pertanyaan.close()
    jawaban.close()

# jika tidak siap
else :

    # jika tidak siap
    print(b.hangman[5])
    print('Budi mati dong')




