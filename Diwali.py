import turtle
import random
import pygame
import threading
import time

# --- Screen setup ---
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("💥 Happy Diwali Celebration 💥")
turtle.colormode(255)

# --- Ask name ---
name = screen.textinput("Your Name", "Enter your name:")

# --- Start music instantly ---
def play_music():
    pygame.mixer.init()
    pygame.mixer.music.load("diwali_music.mp3")
    pygame.mixer.music.play(-1)

threading.Thread(target=play_music, daemon=True).start()

# --- Draw flower ---
flower = turtle.Turtle()
flower.speed(0)
flower.hideturtle()

flower_colors = [(255, 105, 180), (255, 182, 193), (255, 69, 0), (255, 215, 0)]
flower.pensize(3)
for i in range(36):
    flower.color(random.choice(flower_colors))
    flower.circle(100)
    flower.right(10)

# --- Write greeting text BELOW flower (in white) ---
writer = turtle.Turtle()
writer.hideturtle()
writer.color("Gold")
writer.penup()
writer.goto(0, -270)  # Position below the flower
writer.write(
    f"✨ Happy Diwali {name}!\n Let the Diya you light today reflect\n the brightness of your soul. 🎆🪔",
    align="center",
    font=("Verdana", 16, "bold")
)

# --- Draw diamond sparkles beside the flower ---
def draw_side_diamonds():
    sparkle = turtle.Turtle()
    sparkle.hideturtle()
    sparkle.speed(0)
    sparkle.color(173, 216, 230)  # light blue (diamond)
    sparkle.penup()

    # Left and right positions (beside flower)
    left_positions = [(-250, 100), (-230, 50), (-210, 0), (-230, -50), (-200, -100)]
    right_positions = [(250, 100), (230, 50), (210, 0), (230, -50), (200, -100), (260, -80)]

    for pos in left_positions + right_positions:
        sparkle.goto(pos)
        sparkle.write("✨", align="center", font=("Arial", 18, "bold"))

draw_side_diamonds()

# --- Fireworks (brighter & away from the flower) ---
def draw_firework(x, y):
    fw = turtle.Turtle()
    fw.hideturtle()
    fw.speed(0)
    fw.penup()
    fw.goto(x, y)
    fw.pendown()

    # 3 glow layers for brightness
    for glow in range(3):
        fw.pensize(3 - glow)
        for i in range(20):
            fw.color(random.choice([
                (255, 255, 0),   # yellow
                (255, 69, 0),    # orange red
                (0, 255, 255),   # cyan
                (255, 20, 147),  # deep pink
                (255, 140, 0),   # dark orange
            ]))
            fw.forward(70 + glow * 10)
            fw.backward(70 + glow * 10)
            fw.right(18)
        fw.penup()
        fw.goto(x, y)
        fw.pendown()

# --- Fireworks burst around the flower ---
positions = [(-250, 200), (-150, 250), (200, 230), (300, 180)]
for pos in positions:
    draw_firework(*pos)
    time.sleep(0.2)

turtle.done()
