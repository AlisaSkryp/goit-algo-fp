import turtle


def draw_branch(branch_length, angle, depth):
    if depth == 0:
        return

    turtle.forward(branch_length)

    next_length = branch_length * 0.75
    
    turtle.right(angle)
    
    draw_branch(next_length, angle, depth - 1)
    turtle.left(angle * 2)

    draw_branch(next_length, angle, depth - 1)
    turtle.right(angle)
    turtle.backward(branch_length)


def main():
    try:
        user_depth = int(
            input("Введіть рівень рекурсії для дерева (оптимально 5-10): ")
        )
    except ValueError:
        print("Будь ласка, введіть ціле число! Використовуємо значення за замовчуванням: 6")
        user_depth = 6

    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Фрактал: Дерево Піфагора")

    turtle.color("darkred")
    turtle.pensize(2)
    turtle.speed(0)
    turtle.left(90)
    turtle.penup()
    turtle.goto(0, -250)
    turtle.pendown()

    initial_length = 120
    branch_angle = 30

    print("Малюю дерево... Зачекайте, будь ласка.")

    draw_branch(initial_length, branch_angle, user_depth)

    print("Малювання завершено!")

    screen.exitonclick()


if __name__ == "__main__":
    main()