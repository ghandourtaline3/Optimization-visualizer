import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Function that gives the height.
def f(x,y):   
    return x**2 + y**2
# the computer can't calculate every point so we take samples
x = np.linspace(-3, 3, 50) # 50 evenly spaced numbers from -3 to 3 so we have a lot of tiles that make the figure look smoother.
y = np.linspace(-3, 3, 50)
X,Y = np.meshgrid(x, y)    # every (x, y) combination, pairs every x with every y
Z = f(X, Y) # calls the function and runs it on every point at once, without a loop. That's what NumPy is for.

fig = plt.figure()
ax = fig.add_subplot(projection="3d") #adds 3D axes to it.
ax.plot_surface(X, Y, Z, cmap="viridis") #colors the tiles by height
plt.show()

# Fucntion that calculates the gradient at a point
def gradient(x, y):
    h = 0.00001 # is a tiny number since the rule of partial derivatives is example df/dx ≈ (f(x + h, y) − f(x − h, y)) / (2h)
    dx = (f(x+h, y)- f(x - h, y)) / (2 * h)
    dy = (f(x, y+h) - f(x, y-h)) / (2 * h)
    return dx, dy
print(gradient(1, 2)) # the result shows that the gradient points uphill, so we take a small step in the opposite direction

# Fucntion that walks downhill one small step at a time and records where it has been.
def gradient_descent(x, y, rate = 0.1, steps = 50): # rate is important since it decides how big each step is.
    path = [(x, y)]    #remembers where we have been
    for i in range(steps):
        dx, dy = gradient(x, y)
        x = x - rate*dx #step downhill in x
        y = y - rate*dy #step downhill in y
        path.append((x,y))
    return path
path = gradient_descent(2.0, 2.0)
print(path[:3]) #first three points
print(path[-1]) #last point

# we are goint to draw the path now
xs = []
ys = []
for px, py in path:
    xs.append(px)
    ys.append(py)   
plt.figure()
plt.contour(X, Y, Z, levels = 20) # the height lines
plt.plot(xs, ys, "o-", color= "red") # the path
plt.plot(0, 0, "k*",markersize = 12) # the true minimum
plt.xlabel("x")
plt.ylabel("y")
plt.title("Gradient descent")
plt.show()

#animation
dot, = plt.plot([], [], "bo", markersize = 10)

# Function that draws one picture of the animation.
def update(frame):
    px, py = path[frame] #gets poin number "frame" from path
    dot.set_data([px],[py])
    return dot,
ani = FuncAnimation(plt.gcf(), update, frames = len(path), interval = 200)
ani.save("descent.gif", writer = "pillow", fps = 5)
plt.show()