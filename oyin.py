import turtle

# Ranglarni o'zingiz o'zgartirishingiz mumkin
ASOSIY = "#F5C400"   # qalqon rangi
QORA = "#111111"     # chiziq va matn rangi
FON = "#FFFFFF"

ekran = turtle.Screen()
ekran.setup(600, 700)
ekran.bgcolor(FON)
ekran.title("NEFTCHI - 7 marta chempion!")

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
turtle.tracer(0)

def yulduz(x, y, olcham, rang):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color(rang)
    t.begin_fill()
    for _ in range(5):
        t.forward(olcham)
        t.right(144)
    t.end_fill()
    t.penup()

# Qalqon
nuqtalar = [(-150, 200), (150, 200), (150, 0), (100, -120), (0, -220),
            (-100, -120), (-150, 0)]
t.penup()
t.goto(nuqtalar[0])
t.pendown()
t.color(QORA, ASOSIY)
t.pensize(8)
t.begin_fill()
for p in nuqtalar[1:] + [nuqtalar[0]]:
    t.goto(p)
t.end_fill()

# Katta "7" raqami
t.penup()
t.goto(0, -30)
t.color(QORA)
t.write("7", align="center", font=("Arial", 110, "bold"))

# Klub nomi
t.goto(0, 120)
t.write("NEFTCHI", align="center", font=("Arial", 32, "bold"))

# 7 ta yulduz (yoy shaklida)
import math
for i in range(7):
    burchak = math.radians(180 - i * 30)
    x = 230 * math.cos(burchak) * 0.9
    y = 120 + 230 * math.sin(burchak) * 0.9
    yulduz(x - 12, y - 8, 28, "#F5C400")

# Pastdagi yozuv
t.goto(0, -290)
t.color(QORA)
t.write("7 MARTA CHEMPION!", align="center", font=("Arial", 22, "bold"))

turtle.update()
ekran.mainloop()