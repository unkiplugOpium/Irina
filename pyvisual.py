import math
import time
from turtle import*

def heart_1(M):

    return 15*math.sin(M)**3

def heart_2(M):

    return 12*math.cos(M)-5*\
    math.cos(2*M)-2*\
    math.cos(3*M)-\
    math.cos(4*M)

speed(0)
bgcolor("black")

for i in range(380):
    goto(heart_1(i)*18, heart_2(i)*18)
    for j in range(1):
        color("red")
        goto(0,0)

penup() 
goto(0, -420)
color("white")             
write("Eu te iubesc Irina!", align="center", font=("Caveat", 36, "normal"))
hideturtle()          

done()
