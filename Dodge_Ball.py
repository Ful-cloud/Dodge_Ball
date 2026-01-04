 #this game is about dodging a ball was made by abdullah alamir
#imported turtle module
import turtle
import random
import tkinter.messagebox
import time



#screen initialize
wind = turtle.Screen()

#give the game a title
wind.title("Dodge ball")

#give the screen a color
wind.bgcolor("black")

#setting up the dimensions from height and width
wind.setup(width=800 , height=600)

#prevent the screen to update itself automatically so i can specify it
wind.tracer(0)

ball=turtle.Turtle()          #identify the speed
ball.shape("circle")   #identify the shape
ball.color("blue")     #identify the color
ball.penup()           #make the turtle doesn't draw while moving






char = turtle.Turtle()
char.shape("square")   #identify the shape
char.color("red")     #identify the color
char.penup()           #make the turtle doesn't draw while moving
char.goto( 0 , 0)    #identify the starting position of turtle



score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(350 , 260)
score_display.write(f"Score:{score}" , font =("Arial", 16 , "bold"))





x_speed = random.choice([-3 , 5])
y_speed = random.choice([-3 , 5])
    





#functions
def char_up(): #this is the function
    y = char.ycor() # it says y = coordinates of char
    y += 20            #it icrease coordinate by 20 px
    char.sety(y)    #it give the new coordinates of y

def char_down():
    y = char.ycor()
    y -= 20
    char.sety(y)
    
def char_right(): #this is the function
    x = char.xcor() # get y coordinates of char
    x += 20            # set the y to increase by 20
    char.setx(x)    # set the y of madrab1 to the new y coordinates

def char_left():
    x = char.xcor()
    x -= 20            # set the y to decrease by 20
    char.setx(x)
    
def check_collision():  #check collision
    return abs(char.xcor() - ball.xcor()) < 20 and abs(char.ycor() - ball.ycor()) < 20 




def reset_game(): #reset the game if collision is true
    global x_speed , y_speed , score , start_time
    ball.goto(random.randint(-350 , 350), random.randint(-250,250))
    x_speed = random.choice([ -3, 5])
    y_speed = random.choice([ -3, 5])
    char.goto(0,0)
    score = 0 
    score_display.clear()
    score_display.write(f"Score:{score}" , font =("Arial", 16 , "bold"))
    start_time = time.time()
    
    
    
    
reset_game() # achieve reset function
start_time = time.time()

    
    




     
        



        
    
    
#keyboard bindings
wind.listen() # tell the window to expect keyboard input
wind.onkeypress(char_up , "w") # it make if w is paressed make the function
wind.onkeypress(char_down , "s")
wind.onkeypress(char_right , "d") # it make if w is pressed make the functiond
wind.onkeypress(char_left , "a")


while True:
    wind.update() #updates the screen every time the loop runs
    
    ball.setx(ball.xcor() + x_speed)
    ball.sety(ball.ycor() + y_speed)
    

   
 
    
    if check_collision():
        elapsed_time = int(time.time() - start_time)
        response = tkinter.messagebox.askyesno("Game over" , f"you survived {elapsed_time} seconds!!\nPlay again?")
        if response:
            reset_game()
            start_time = time.time()
        else :
            break
        

    
    
    
        if int(time.time() - start_time) % 5 ==0 :
          if abs(x_speed) < 10 and abs(y_speed ) < 10:
            x_speed *= 0.1
            y_speed *= 0.1
        score = int(time.time() - start_time)
        score_display.clear()
        score_display.write(f"Score:{score}" , font =("Arial", 16 , "bold"))
        time.sleep(0.02)
       

        
        
    
    if char.xcor() > 380:
        char.goto(0 , 0)
        
    if char.xcor() < -380:
        char.goto(0 , 0)        
    
    if char.ycor() > 280:
        char.goto(0 , 0)        
        
    if char.ycor() < -280:
        char.goto(0 , 0) 
        
        
    if ball.xcor() > 380 or ball.xcor() < -380:
        x_speed *= -1
        
    if ball.ycor() > 280 or ball.ycor() <  -280:
         y_speed *= -1    
         

    

    
    

        
        

         
 