# a121_catch_a_turtle.py
#-----import statements-----
import turtle
import random
wn=turtle.Screen()

#-----game configuration----
t_color = "pink"
wn.addshape("ws.gif")

#-----initialize turtle-----
t = turtle.Turtle()
t.color(t_color)

t.shape("ws.gif")
t.shapesize(0.3)
t.penup()
a=0

sw = turtle.Turtle()
sw.penup()
sw.hideturtle()
sw.goto(250,250)

# scoreboard
font_setup = ("Arial",20,"normal")

# countdown
c=turtle.Turtle()
c.penup()
c.goto(0,250)
c.hideturtle()
font_setup = ("Arial", 20, "normal")
timer = 30
counter_interval = 1000   #1000 represents 1 second
timer_up = False

def countdown():
  global timer, timer_up
  c.clear()
  if timer <= 0:
    c.write("Time's Up!", font=font_setup)
    timer_up = True
  else:
    c.write("Timer: " + str(timer), font=font_setup)
    timer -= 1
    c.getscreen().ontimer(countdown, counter_interval) 


#-----game functions--------
def t_clicked(x,y):
    global timer_up
    if (timer_up == False):
        change_position()
        update_score()
        sw.clear()
        sw.write(a,font=font_setup)
    else:
        t.hideturtle()
       

def update_score():
    global a
    a+=1
    print(a)


def change_position():
    new_xpos=random.randint(-170,170)
    new_ypos=random.randint(-170,170)
    t.goto(new_xpos,new_ypos)


#-----events----------------
wn.bgpic("bgpic.gif")
t.onclick(t_clicked)
countdown()
wn.mainloop()