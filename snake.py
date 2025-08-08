import turtle
import time
import random

delay=0.1
body_segments =[]
score = 0
high_score = 0

wn = turtle.Screen()
# title
wn.title("Juego Snake")
# windows size
wn.setup(width=600, height=600)
# background color
wn.bgcolor('light green')

# Head settings
# Turtle obj
head = turtle.Turtle()
# para que se quede fijo:
head.speed(0)
# shape
head.shape('square')
# head color
head.color('green')
# para no dejar rastro de la animacion:
head.penup()
# center
head.goto(0, 0)
#para hacer que el programa espere  que yo le de otra direccion
head.direction ="stop"



# food config
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)
food.direction = "stop"


text = turtle.Turtle()
text.speed(0)
text.color('white')
text.penup()
text.hideturtle()
text.goto(0, 260)
text.write(f'Score 0        Higt Score: 0', align="center", font=("arial", 24))


def mov():
    if head.direction == "up":
        #almacenar el valor actual de la coor Y:
        y = head.ycor()
        head.sety(y + 10)

    if head.direction == "down":
        #almacenar el valor actual de la coor Y:
        y = head.ycor()
        head.sety(y - 10)

    if head.direction == "right":
        #almacenar el valor actual de la coor Y:
        y = head.xcor()
        head.setx(y + 10) 

    if head.direction == "left":
        #almacenar el valor actual de la coor Y:
        y = head.xcor()
        head.setx(y - 10)            

def dirUp():
    head.direction = "up"
def dirDown():
    head.direction = "down"    
def dirRight():
    head.direction = "right"
def dirLeft():
    head.direction = "left"


#Conectar el teclado:
wn.listen()
wn.onkeypress(dirUp, "Up")
wn.onkeypress(dirDown, "Down")
wn.onkeypress(dirRight, "Right")
wn.onkeypress(dirLeft, "Left")


while True:
    wn.update()

    if head.xcor() > 280 or head.xcor() < -280 or head.ycor() > 280 or head.ycor() < -280:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"   

        # Esconder segmentos:
        for segment in body_segments:
            segment.goto(1000, 1000)
       
        body_segments.clear()    
        score = 0
        text.clear()         
        text.write(f'Score {score}        Higt Score: {high_score}', align="center", font=("arial", 24))
          

    # Colisiones head vs food 
    if head.distance(food) < 20:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        news_segments = turtle.Turtle()
        news_segments.speed(0)
        news_segments.shape('square')
        news_segments.color('yellow')
        news_segments.penup()
        body_segments.append(news_segments) 

        score +=10
        if score > high_score:
            high_score = score

        text.clear()         
        text.write(f'Score {score}        Higt Score: {high_score}', align="center", font=("arial", 24))       


    totalSeg = len(body_segments)
                  
    for i in range(totalSeg - 1, 0, -1):
        x=body_segments[i-1].xcor()
        y=body_segments[i-1].ycor()
        body_segments[i].goto(x, y)

    if totalSeg > 0:
        x = head.xcor()  
        y = head.ycor() 
        body_segments[0].goto(x, y)     
  
    mov()
    #colisiones con el propio cuerpo
    for segment in body_segments:
        if segment.distance(head) < 10:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"


            for segment in body_segments:
                segment.goto(1000, 1000)

            body_segments.clear()

            score = 0
            text.clear()         
            text.write(f'Score {score}        Higt Score: {high_score}', align="center", font=("arial", 24))
    
    time.sleep(delay)


turtle.done()
