import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_curve(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)   # максимальна швидкість
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)       

    window.mainloop()

# --- Основна частина програми ---
def main():
    try:
        order = int(input("Введіть рівень рекурсії (наприклад, 0-6): "))
        if order < 0:
           print("Рівень рекурсії не може бути від'ємним.")
        else:
           draw_koch_curve(order)
    except ValueError:
        print("Будь ласка, введіть ціле число.")

# Виклик функції
main()

