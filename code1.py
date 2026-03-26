'''turtle:
module,which is used for doc prespective
turtle class &screen setup
1.Turtle()-pen"that draws"
2.Screen() or turtle.screen()-graphics manage
3.done() or mainloop()
movement:
fd(distance) or forward(distance)
bk(distance) or backward(distance)
goto(x,y) or setpos(x,y)
setx(x)
sety(y)
home()-(0,0)
teleport(x,y)
turning or orientation ::
right(angle) or  rt(angle)
left(angle)   or lt(angle)
setheading()

pencontrol:
pendown() or pd() or down()
penup() or pu() or up()
pensize(width) or width()
reset()

colours& filling:
color(color name)
pencolor()
fillcolor()


shapes:
circle(r,extent=None)
dot(size)
stamp()
undo()
speed(value)
'''


#square
'''import turtle
t=turtle.Turtle()
t.speed(5)
for _ in range(4):
    t.forward(100)
    t.right(90)
turtle.done()'''

#looping square
'''import turtle
t= turtle.Turtle()
t.speed(5)
for i in range(100):
    t.forward(i*2)
    t.right(90)
turtle.done()'''

#star
'''import turtle
t= turtle.Turtle()
t.speed(10)
colors=["purple"]
for i in range(36):
    t.color(colors[i%1])
    t.forward(200)
    t.right(170)
turtle.done()'''

#
import turtle
numcircles=120
maxradius=300
rotationangle=12
pensize=3
speed=0
colors=["red","orange","yellow","blue"]
backgroundcolor="black"
fillshapes=False
addcenterdot=True
centerdotcolor="white"
centerdotsize=50
screen=turtle.Screen()
screen.bgcolor(backgroundcolor)
screen.setup()