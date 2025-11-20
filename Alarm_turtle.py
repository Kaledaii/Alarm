from playsound import playsound
import time
import turtle

HEIGHT, WIDTH = 500, 500

def setup_screen():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Alarm⏰")
    return screen

def draw_box():
    box = turtle.Turtle()
    box.hideturtle()
    box.pensize(3)
    box.color("black")
    box.penup()
    box.goto(-100, 40)   # top-left corner
    box.pendown()
    for _ in range(2):   # draw rectangle
        box.forward(200)   # width
        box.right(90)
        box.forward(80)    # height
        box.right(90)


def alarm(seconds):
    screen = setup_screen()
    draw_box()
    screen.bgcolor("green")
    # One turtle for the label
    label = turtle.Turtle()
    label.hideturtle()
    label.penup()
    label.goto(0, 50)  # place label higher
    label.write("Alarm⏰", align="center", font=("Arial", 36, "bold"))

    # Another turtle for the countdown
    timer_pen = turtle.Turtle()
    timer_pen.hideturtle()
    timer_pen.penup()
    timer_pen.goto(0, -20)  # place timer below

    time_elapsed = 0
    while time_elapsed < seconds:
        time_left = seconds - time_elapsed
        minutes_left = time_left // 60
        seconds_left = time_left % 60

        timer_pen.clear()
        timer_pen.write(f"{minutes_left:02d}:{seconds_left:02d}",
                        align="center", font=("Arial", 24, "bold"))

        time.sleep(1)
        time_elapsed += 1
    else:
        timer_pen.clear()
        screen.bgcolor("red")  
        timer_pen.write("00:00", align="center", font=("Arial", 24, "bold"))
        playsound("alarm.mp3")
        turtle.bye()


minutes = int(input("How many minutes to wait: "))
seconds = int(input("How many seconds to wait: "))
timer = (minutes * 60) + seconds
alarm(timer)

