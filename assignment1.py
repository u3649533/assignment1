from turtle import *

def angryface():
    speed(10)
    bgcolor("yellow")
    pensize(10)
    penup()
    pensize(10)
    goto(0,200)
    pendown()
    circle(-250)
    penup()
    pensize(30)
    goto(-100,0)
    pendown()
    circle(10)
    penup()
    goto(100,0)
    pendown()
    circle(10)
    penup()
    pensize(20)
    goto(-30,-100)
    pendown()
    seth(45)
    circle(-120,45)

    exitonclick()

def bow():
    speed(30)
    bgcolor("pink")
    for i in range(30):
        penup()
        goto(-200 + i * 15, 135)
        seth(-90)
        pendown()
        pensize(10)
        circle(120 - i * 8)
    
    exitonclick()

while True:
    a = input("---- Please select what you want to draw:\n"
              " (1 for angryface, 2 for bow,3 for exit)\n"
              "Your selection is: ")
    try:
        a = eval(a)
        if a == 1:
            angryface()
        elif a == 2:
            bow()
        #elif a == 3:
        #    draw_spiral()
        #elif a == 4:
            #draw_spiderMan()
        else:
            break
    except:
        print("Please input the value in [1,2]")
