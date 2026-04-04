import turtle
import time

def sierpinski_curve(depth, length, angle):
    """Рекурсивна функція для кривої Серпінського"""
    if depth == 0:
        turtle.forward(length)
    else:
        sierpinski_curve(depth - 1, length, -angle)
        turtle.left(angle)

        sierpinski_curve(depth - 1, length, angle)
        turtle.left(angle)

        sierpinski_curve(depth - 1, length, -angle)

def measure_execution_times(max_depth, length):
    """Вимірює час малювання для різних глибин"""
    times = []
    turtle.tracer(0, 0)

    for current_depth in range(max_depth + 1):
        turtle.clear()
        turtle.penup()
        turtle.goto(-200, 0)
        turtle.pendown()
        turtle.setheading(0)

        start_time = time.perf_counter()
        sierpinski_curve(current_depth, length, 60)
        turtle.update()
        end_time = time.perf_counter()

        times.append(end_time - start_time)

    return times

def draw_graph(times):
    """Малює графік часу з підписом над точками"""
    turtle.clear()
    turtle.tracer(1, 10)

    start_x, start_y = -200, -200
    max_time = max(times) if max(times) > 0 else 1
    graph_width, graph_height = 400, 300

   
    turtle.penup()
    turtle.goto(start_x, start_y)
    turtle.pendown()
    turtle.forward(graph_width)

    turtle.penup()
    turtle.goto(start_x, start_y)
    turtle.setheading(90)
    turtle.pendown()
    turtle.forward(graph_height)

    
    turtle.setheading(0)
    x_step = graph_width / (len(times) - 1) if len(times) > 1 else graph_width

    turtle.penup()
    for i, t in enumerate(times):
        x = start_x + i * x_step
        y = start_y + (t / max_time) * (graph_height - 50)

        turtle.goto(x, y)
        turtle.pendown()
        turtle.dot(8, "blue")
        turtle.penup()

        
        turtle.goto(x, y + 15)
        turtle.write(f"{t:.3f}s", align="center", font=("Arial", 10, "normal"))

    turtle.update()

if __name__ == "__main__":
    screen = turtle.Screen()
    times = measure_execution_times(10, 5)  
    draw_graph(times)
    screen.mainloop()
