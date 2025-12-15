import matplotlib.pyplot as plt
import random
import time

n = 5000  
r = 0.5   #radius
x_inside, y_inside = [], []
x_outside, y_outside = [], []
inside_circle = 0
inside_diamond = 0

plt.ion()
fig, ax = plt.subplots()
ax.set_aspect('equal')

# circle = plt.Circle((0, 0), r, color='green', fill=False)
# ax.add_artist(circle)

diamond_x = [r, -r, -r, r, r]
diamond_y = [0, -r, 0, r, 0]
# ax.plot(diamond_x, diamond_y, color='green')

plt.xlim(-r, r)
plt.ylim(-r, r)

for i in range(1, n + 1):
    x = random.uniform(-r, r)
    y = random.uniform(-r, r)



    if x <= 0 and x * x + y * y <= r * r:
        ax.scatter(x, y, color='green', s=2)

    elif abs(x) + abs(y) <= r:
        ax.scatter(x, y, color='blue', s=2)
    else:
        ax.scatter(x, y, color='red', s=2)


    
    # ratio = inside_diamond / i
    # est_area = ratio * 4 * r * r  # since square area = 4r²
    # ax.set_title(f"Monte Carlo Diamond: Area ≈ {est_area:.4f} | Points: {i}")

   
    # plt.pause(0.01)

plt.ioff() 
plt.show()
