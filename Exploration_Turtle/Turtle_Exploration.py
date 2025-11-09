

# # # Turtle
# #
import turtle
import math
from turtle import *

pen = turtle.Turtle()
pen.speed()


# # Persegi
# pen.forward(100)
# pen.left(90)
# pen.forward(100)
# pen.left(90)
# pen.forward(100)
# pen.left(90)
# pen.forward(100)

# for i in range(3):
#     pen.forward(100)
#     pen.left(45)


# # Segitiga
# pen.forward(100)
# pen.left(120)
# pen.forward(100)
# pen.left(120)
# pen.forward(100)

# # Goto = menuju yang ada di titik kordinatnya
# # Pen Up = mengangkat pulpen
# # Pen Down = menaruh pulpen
# pen.forward(100)
# pen.penup()
# pen.goto(0, 100)
# pen.pendown()
# pen.forward(100)
# pen.hideturtle()


# # Rumah

# # Persegi
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)
pen.forward(100)
pen.left(90)

# # Segitiga
pen.penup()
pen.goto(0, 100)
pen.pendown()
pen.forward(100)
pen.left(120)
pen.forward(100)
pen.left(120)
pen.forward(100)

# # Jajar Genjang Atas
pen.penup()
pen.goto(50, 185)
pen.pendown()
pen.left(130)
pen.forward(150)
pen.right(70)
pen.forward(100)
pen.right(110)
pen.forward(150)

# # Jajar Genjang Bawah
pen.penup()
pen.goto(100, 100)
pen.right(180)
pen.forward(150)
pen.pendown()
pen.right(100)
pen.forward(100)
pen.right(80)
pen.forward(150)

# # Pintu
pen.penup()
pen.goto(25, 0)
pen.pendown()
pen.right(100)
pen.forward(60)
pen.right(90)
pen.forward(50)
pen.right(90)
pen.forward(60)

pen.hideturtle()
turtle.done()




# Hati
def heart(k):
    return 15*math.sin(k)**3
def heart1(k):
    return 12*math.cos(k)-5*\
        math.cos(2*k)-2*\
        math.cos(3*k)-\
        math.cos(4*k)
                
speed(100)
bgcolor('black')
for i in range(6000):
    goto(heart(i)*20,heart1(i)*20)
    for j in range(5):
        color('pink')
        
done()