import math
import time
from turtle import *

def heart_1(M):
    return 15 * math.sin(M)**3

def heart_2(M):
    return 12 * math.cos(M) - 5 * \
    math.cos(2*M) - 2 * \
    math.cos(3*M) - \
    math.cos(4*M)

speed(0)
bgcolor("black")

# Desenarea inimii
for i in range(380):
    goto(heart_1(i) * 18, heart_2(i) * 18)
    for j in range(1):
        color("red")
        goto(0, 0)


stilou_text = Turtle()
stilou_text.hideturtle()
stilou_text.penup()
stilou_text.goto(0, -400)  
stilou_text.color("white")


mesaj = "Eu te iubesc Irina!\nTi u menia samaia luciaia"
text_curent = ""


time.sleep(1)


for litera in mesaj:
    text_curent += litera
    stilou_text.clear()
    stilou_text.write(text_curent, align="center", font=("Caveat", 36, "normal"))
    
  
    if litera == " ":
        time.sleep(0.3)     
    elif litera == "\n":
        time.sleep(0.8)      
    else:
        time.sleep(0.1)     

done()