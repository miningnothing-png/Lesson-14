import turtle
turtle.Screen().bgcolor("white")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()
nsides = 6
silen = 70
angle = 360.0 / nsides

for i in range(nsides):
    polygon.forward(silen)
    polygon.right(angle)

turtle.done()