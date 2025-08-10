# Import libraries
import numpy as np
from matplotlib import pyplot as plt
from PIL import Image
import time

# Do a given number of random plots
def do_random_draws(runs, draw_type):
    # Close old figures
    plt.close("all")
    
    # Plot random lines
    for i in range(0, runs):
        # Choose random points
        rand_a = (np.random.randint(0, GRID_SIZE[0]), np.random.randint(0, GRID_SIZE[1]))
        rand_b = (np.random.randint(0, GRID_SIZE[0]), np.random.randint(0, GRID_SIZE[1]))
        
        # Plot the line
        rand_grid = np.zeros([GRID_SIZE[0], GRID_SIZE[1]])
        draw_type(rand_grid, rand_a, rand_b)
        plt.figure()
        plt.imshow(rand_grid)

# Do known edge cases
def do_edge_case_draws(draw_type):
    # Close old figures
    plt.close("all")
    
    # Create local grid
    edge_grid = np.zeros([GRID_SIZE[0], GRID_SIZE[1]])
    
    # Points
    bresenham_classic(edge_grid, (0, 0), (0, 0))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (int(GRID_SIZE[1] * 0.3), int(GRID_SIZE[1] * 0.6)), \
                         (int(GRID_SIZE[1] * 0.3), int(GRID_SIZE[1] * 0.6)))
    plt.figure()
    plt.imshow(edge_grid)
    
    # Edges
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (0, 0), (GRID_SIZE[0] - 1, 0))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (0, GRID_SIZE[1] - 1), (0, 0))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (0, GRID_SIZE[1] - 1), (GRID_SIZE[0] - 1, GRID_SIZE[1] - 1))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    bresenham_classic(edge_grid, (GRID_SIZE[0] - 1, 0), (GRID_SIZE[0] - 1, GRID_SIZE[1] - 1))
    plt.figure()
    plt.imshow(edge_grid)
    
    # Slopes
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (int(GRID_SIZE[0] * 0.2), int(GRID_SIZE[1] * 0.5)), \
                         (int(GRID_SIZE[0] * 0.8), int(GRID_SIZE[1] * 0.5)))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (int(GRID_SIZE[0] * 0.5), int(GRID_SIZE[1] * 0.2)), \
                         (int(GRID_SIZE[0] * 0.5), int(GRID_SIZE[1] * 0.8)))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (int(GRID_SIZE[0] * 0.2), int(GRID_SIZE[1] * 0.2)), \
                         (int(GRID_SIZE[0] * 0.8), int(GRID_SIZE[1] * 0.5)))
    plt.figure()
    plt.imshow(edge_grid)
    
    edge_grid = reset_grid(edge_grid)
    draw_type(edge_grid, (int(GRID_SIZE[0] * 0.8), int(GRID_SIZE[1] * 0.2)), \
                         (int(GRID_SIZE[0] * 0.2), int(GRID_SIZE[1] * 0.8)))
    plt.figure()
    plt.imshow(edge_grid)
    
# Normal Bresenham, assuming a frame buffer
def bresenham_classic(grid, point_a, point_b):
    # Determine top point
    point_low = (0, 0)
    point_high = (0, 0)
    if (point_a[0] > point_b[0]):
        point_low = point_b
        point_high = point_a
    else:
        point_low = point_a
        point_high = point_b
    print("Bottom point: " + str(point_low) + ", Top point = " + str(point_high))
    
    # Determine deltas
    dx = point_high[1] - point_low[1]
    dy = point_high[0] - point_low[0]
    print("dy = " + str(dy) + ", " + "dx = " + str(dx))
    
    
    # Initial distance calculation
    D_cur = (2 * dy) + dx
    y_cur = point_low[0]
    
    # Store X sweep direction
    x_low_bound = point_low[1]
    x_high_bound = point_high[1]
    x_dir = 0
    
    # Determine X sweep direction
    if (x_low_bound < x_high_bound):
        x_dir = 1
    else:
        x_dir = -1
        
    # Determine slope
    y_incr = 1
    
    # Iterate through X
    print("X sweep: " + str(x_low_bound) + " " + str(x_high_bound) + " " + str(x_dir))
    for x_cur in range(x_low_bound, x_high_bound, x_dir):
        print("y_cur = " + str(y_cur) + ", x_cur = " + str(x_cur) + ", D_cur = " + str(D_cur))
        grid [y_cur, x_cur] = 4
        if (D_cur > 0):
            y_cur += y_incr
            if (dx < 0):
                D_cur += 2 * dx
            else:
                D_cur -= 2 * dx
        D_cur += 2 * dy
    
    # Color endpoints
    grid[point_low] = 5
    grid[point_high] = 5
    print("Top: " + str(point_low))
    print("Bot: " + str(point_high))

# Full FPGA emulation for RTB
def draw_line(grid, point_a, point_b):
    for y_cur in range(0, GRID_SIZE[0]):
        for x_cur in range(0, GRID_SIZE[1]):
            pass

