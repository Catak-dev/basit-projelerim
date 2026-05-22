import turtle

turtle.shape("turtle")

for x in range(10):
    for y in range(10):
        turtle.penup()
        turtle.goto(-300 + x*60,-100 + y*30)
        turtle.pendown()
        turtle.write(str(x)+" x "+str(y)+" = "+str(x*y))

turtle.penup()
turtle.goto(0, -250)
turtle.done()