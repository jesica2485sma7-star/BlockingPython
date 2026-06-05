# Set up the turtle screen and set background color to white
screen = turtle.Screen ()
screen.bgcolor("white")

# Create a new turtle and set its speed to the fastest possible
pen = turtle.Turtle()
pen.speed (0)

# Set the fill color to red
pen.fillcolor("red")
pen.begin_fill()

# Draw the circle eith a radius of 100 pixels
pen.circle(100)

# End the fill andd stop drawing
pen.end_fill()
pen.hideturtle()

# Keep the turtle window open until it is manually closed
turtle.done()