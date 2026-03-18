from turtle import *
t = Turtle()

t.speed(0)
#Quadrado sem loop
#t.fd(100)
#t.right(90)
#t.fd(100)
#t.right(90)
#t.fd(100)
#t.right(90)
#t.fd(100)
#t.right(90)


#Quadrado com loop
#for _ in range(4):
  #  t.fd(100)  
 #   t.right(90)

#t.goto(300,130)

#plano cartesiano

#t.fd(350)
#t.backward(700)
#t.fd(350)
#t.left(90)
#t.fd(350)
#t.left(180)
#t.forward(700)
t.pu()
t.goto(-350, 0)
t.pd()
t.color("black")
t.right(180)
t.stamp()
t.right(180)
t.forward(700)
t.stamp()
t.pu()
t.goto(0, 350)
t.pd()
t.left(90)
t.stamp()
t.right(180)
t.forward(700)
t.stamp()
#primeira forma
t.pu()
t.goto(150, -300)
t.color("Pink")
t.begin_fill()
color1 = textinput("obter cor", "me diga uma cor")
t.fillcolor(color1)
t.pd()
t.left(90)
t.forward(250)
t.left(135)
t.forward(250)
t.left(90)
t.forward(250)
t.right(225)
t.forward(140)
t.end_fill()

#segundaforma
t.pu()
t.goto(150, 300)
t.pd()
t.color("yellow")
color2 = textinput("obter cor", "me diga uma cor")
t.begin_fill()
t.fillcolor(color2)
t.right(90)
t.forward(100)
t.left(90)
t.forward(250)
t.left(90)
t.forward(100)
t.left(90)
t.forward(250)
t.end_fill()

#terceira forma
t.pu()
t.goto(-50, 50)
t.pd()
t.color("green")
color3 = textinput("obter cor", "me diga uma cor")
t.fillcolor(color3)
t.begin_fill()
for _ in range(3):
    t.rt(45)
    t.fd(150)
t.rt(135)
t.fd(350)
t.end_fill()

#quartaforma

t.pu()
t.goto(-350, -200)
t.pd()
color4 = textinput("obter cor", "me diga uma cor")
t.color("brown")
t.fillcolor(color4)
t.begin_fill()
for _ in range(8):  
    t.forward(100)
    t.left(45)
t.end_fill()


#tentativa spiral
t.pu()
t.goto(200, 200)
t.pd()

for i in range(80):
    t.forward(i)
    t.right(22)


mainloop()
