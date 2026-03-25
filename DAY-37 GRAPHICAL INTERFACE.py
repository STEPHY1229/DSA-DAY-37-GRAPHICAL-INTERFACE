#                          TURTLE:


''' it is a module, which is used for doc perspective

 turtle class & screen setup
 
1. Turtle() --> it is used to create a turtle object (pen "that draws")

2. Screen() or turtle.screen() --> it is used to create a screen object (graphics manage)

3. done() or mainloop()

movement:
fd(distance) or forward(distance)
bk(distance) or backward(distance)
goto(x,y) or setpos(x,y)
setx(x)
sety(y)ṅ
home() (0,0)
teleport(x,y) ==> taking-off pen

turning or orientation:
right(angle) rt(angle)
left(angle)  lt(angle)
setheading()

pencontrol:
pendown()  pd()  down() ==> start writing
penup()   pu()   up()  ==> stop writing
pensize(width)    width()
reset()

color & filling:
color(colorname)
pencolor()
fillcolor()

shapes:
circle(r,extent=None)
dot(size)
stamp() ==> to create a copy of the turtle shape at the current position
undo() ==> to undo the last turtle action

speed(value)
'''

# square
'''import turtle 
t=turtle.Turtle()
t.speed(5)
for _ in range(4):
    t.forward(100)
    t.right(90)
turtle.done()'''


#looping square
'''import turtle 
t=turtle.Turtle()
t.speed(5)
for i in range(100):
    t.forward(i*2)
    t.right(90)
turtle.done()'''


#star
'''import turtle
t=turtle.Turtle()
t.speed(10)
colors=["blue"] # no.of colors in a list should be counted and written as i% no.of colors
for i in range(36):
    t.color(colors[i%1]) # i% no.of colors in a list 
    t.forward(200)
    t.right(170)
turtle.done()'''


# MANY COLORS CIRCLE
import turtle 
numcircles= 120
maxradius= 300
rotationangle= 12
pensize= 3
speed= 0
colors=["red", "orange", "yellow", "lime", "cyan", "blue", "purple", "magenta"]
backgroundcolor= "black"
fillshapes= False
addcenterdot= True
centerdotcolor= "white"
centerdotsize=50
screen= turtle.Screen()
screen.bgcolor(backgroundcolor)
screen.setup(width=900, height=700)

t= turtle.Turtle()
t.speed(speed)
t.pensize(pensize)
t.hideturtle()

for i in range(numcircles):
    t.color(colors[i%len(colors)])
    if fillshapes:
        t.begin_fill()
    t.circle(i*(maxradius/numcircles))
    if fillshapes:
        t.end_fill()
    t.right(rotationangle)
if addcenterdot:
    t.penup()
    t.goto(0,0)
    t.dot(centerdotsize,centerdotcolor)
    t.dot(centerdotsize-15, "yellow")
turtle.done()