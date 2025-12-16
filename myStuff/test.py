import turtle
import random
import time
import sys 


#global hide_turtles


#start = 0


#make turtles
adeline = turtle.Turtle()
zoe = turtle.Turtle()
emma = turtle.Turtle()
caitlyn = turtle.Turtle()
names = turtle.Turtle()
writer = turtle.Turtle()
adeline.shape("turtle")
zoe.shape("turtle")
emma.shape("turtle")
caitlyn.shape("turtle")


start_button = turtle.Turtle()
yes_button = turtle.Turtle()
no_button = turtle.Turtle()
start_button.hideturtle()
yes_button.hideturtle()
no_button.hideturtle()
writer.hideturtle()
writer.penup()
names.penup()
font_style = ("Courier",15, "bold")


#set cash
cash_file = "saved_cash.py"
global cash

try:
    with open(cash_file, "r") as file:
        cash_str = file.read().strip()
        cash = float(cash_str)
except FileNotFoundError:
    cash = 500
except ValueError:
    print("Warning: Cash file corrupted. Resetting cash to 500.")
    cash = 500






def save_cash():
    global cash
    global cash_file
    try:
        with open(cash_file, "w") as file:
            file.write(str(cash))
    except Exception as e:
        print(f"Could not save cash: {e}")
    pass


# set screen to racetrack
screen = turtle.Screen()
screen.setup(width=612, height=382)
screen.addshape("racetrack.gif")
screen.addshape("end_screen.gif") # Added this here for end_game to work
my_turtle = turtle.Turtle()
my_turtle.shape("racetrack.gif")


#Random Turtle Colors
turtle_colors_master = ["Blue","DarkOrange", "gold", "SpringGreen1","dodgerblue","darkOrchid1", "VioletRed"]
turtle_names_map = {"1": "Adeline", "2": "Zoe", "3": "Emma", "4": "Caitlyn"}
valid_names = ["Adeline", "Zoe", "Emma", "Caitlyn"] # Defined for robust input checking
valid_guesses = valid_names + [name.lower() for name in valid_names] # Use this for input validation
racers = [adeline, zoe, emma, caitlyn]
finish_line_x = 290
winner = ""
winning_turtle_object = None
all_turtles = [adeline, zoe, emma, caitlyn] # Use all_turtles consistently


def reset_race():
    writer.clear()
    names.clear()
    turtle_colors_current = turtle_colors_master[:]
    y_positions = [58, 19, -19, -58]
    
    # Ensure background is racetrack
    my_turtle.shape("racetrack.gif") 
    
    for i, t in enumerate(racers):
        color = random.choice(turtle_colors_current)
        turtle_colors_current.remove(color)
        
        t.hideturtle()
        t.penup()
        t.speed(0)
        t.color(color)
        t.setheading(0)
        t.shapesize(1,1)
        t.goto(-290, y_positions[i])
        t.showturtle()
        t.speed(random.randint(1,10))


#functions


def write_names():
    names.clear()
    names.hideturtle()
    names.penup()
    
    # Updated to loop for cleaner code, but kept original structure for minimal change
    positions = [43, 5, -30.9, -70]
    turtle_names = ["Adeline", "Zoe", "Emma", "Caitlyn"]
    
    for pos_y, t, name in zip(positions, all_turtles, turtle_names):
        names.goto(0, pos_y)
        names.color(t.pencolor())
        names.write(name, font=font_style, align="center")


def hide_turtles():
    
    adeline.hideturtle()
    zoe.hideturtle()
    emma.hideturtle()
    caitlyn.hideturtle()


def show_turtles():
    
    adeline.showturtle()
    zoe.showturtle()
    emma.showturtle()
    caitlyn.showturtle()


def pen_up():
    adeline.penup()
    zoe.penup()
    emma.penup()
    caitlyn.penup()


def pen_down():
    adeline.pendown()
    zoe.pendown()
    emma.pendown()
    caitlyn.pendown()


#turtle starting position
racers_xcor = (adeline.xcor, zoe.xcor, emma.xcor, caitlyn.xcor)
hide_turtles()
pen_up()
adeline.goto(-290,58)
zoe.goto(-290,19)
emma.goto(-290,-19)
caitlyn.goto(-290,-58)
show_turtles()


finish_line = 290
run_race = True
winning_turtle_object = None
winner = ""



writer.goto(0, screen.window_height() / 2 - 100)


#check winner
def check_winner(winning_turtle_object):
    global winner
    if winning_turtle_object == adeline:
        winner = "Adeline"
    elif winning_turtle_object == zoe:
        winner = "Zoe"
    elif winning_turtle_object == emma:
        winner = "Emma"
    elif winning_turtle_object == caitlyn:
        winner = "Caitlyn"
    else:
        winner = "Unknown"


    for t in all_turtles: 
        if t != winning_turtle_object:
            t.hideturtle()


    writer.goto(0,100)
    writer.color("black")
    writer.write(f"{winner} Wins!", align="center", font=font_style)


finish_line_x = 290



def run_race(turtles_list, finish_x):
    global winning_turtle_object
    
    while True:
        for racer in turtles_list:
            
            random_distance = random.randint(1, 10)
            racer.forward(random_distance)
            
            if racer.xcor() >= finish_x:
                check_winner(racer)
                return racer
        screen.update()
            
def end_game(the_winner):
    
    
    writer.clear()
    names.clear()
    for t in all_turtles:
        t.hideturtle()
        
    my_turtle.showturtle()
    my_turtle.shape("end_screen.gif") 
    
    screen.bgcolor("white")
    the_winner.penup()
    the_winner.goto(0, 0)      
    the_winner.setheading(90)  
    the_winner.shapesize(3, 3)  
    the_winner.showturtle()



play_again = True 

while play_again: 
    writer.clear()
    
    winner = ""
    user_guess = ""
    guessed_name = ""
    bet_amount = 0.0

  
    reset_race()
    write_names()


    prompt_text = "Guess which Turtle is going to win: Adeline, Zoe, Emma, or Caitlyn."
    user_guess = ""
    
    
    while user_guess.title() not in valid_names: 
        user_guess = screen.textinput("Turtle Race Guess", prompt_text)

        if user_guess is None:
            print("Exiting")
            turtle.bye()
            sys.exit() 

        guessed_name = user_guess.title()
        
   

    bet_prompt = f"You have ${cash: .0f}. How much would you like to bet on {guessed_name}?"


    valid_bet = False
    while not valid_bet:
       
        bet_amount_str = screen.textinput("Place Your Bet", bet_prompt)


        if bet_amount_str is None:
            
            print("Betting canceled. Exiting.")
            screen.bye()
            sys.exit()


        try:
            bet_amount = float(bet_amount_str)
            if bet_amount > 0 and bet_amount <= cash:
                valid_bet = True
            else:
                screen.title(f"Invalid bet. You have ${cash}.")
        except ValueError:
            screen.title("Invalid bet. Please enter a number.")


    writer.clear()
    writer.write(
        f"You have picked: {guessed_name} and have bet ${bet_amount}",
        align="center",
        font=(font_style)
    )
    writer.hideturtle()
    time.sleep(2)
    writer.clear()


    
    winner_turtle_object = run_race(all_turtles, finish_line_x)


   
    if winner == guessed_name:
        end_game(winner_turtle_object)
        writer.goto(0, 0)
        writer.write(f"You guessed right! You have made ${bet_amount}",
                     font = font_style, align="center")
        
        writer.goto(0, -15)
        writer.write(f"and now have ${cash + bet_amount}",
                     font = font_style, align="center")
        cash += bet_amount
        save_cash()


    else:
        end_game(winner_turtle_object)
        writer.goto(0, 0)
        writer.write(f"You did not guess the right turtle. You\n"
                     f"have lost ${bet_amount} and now have ${cash - bet_amount}",
                     font = font_style, align="center")
        cash -= bet_amount
        save_cash()

   

    time.sleep(3) 
    
    writer.clear() 
    
    
    if cash <= 0:
        writer.goto(0, 50)
        writer.write("You are out of money! Game Over.", align="center", font=font_style)
        play_again = False
        writer.goto(0, 0)
        writer.write(f"Final Cash: ${cash:.0f}. Thanks for playing!", align="center", font=("Courier", 20, "bold"))
        time.sleep(3)
    else:
        writer.goto(0, 50)
        writer.write("Play Again? (Yes/No)", align="center", font=font_style)

        choice = screen.textinput("Play Again?", "Enter 'yes' or 'no'").lower()
        if choice != 'yes':
            play_again = False
            writer.goto(0, 0)
            writer.write(f"Final Cash: ${cash:.0f}. Thanks for playing!", align="center", font=("Courier", 20, "bold"))

            time.sleep(3)
            cash = 500
            save_cash()
            

   
    writer.clear() 




time.sleep(3)


turtle.bye()