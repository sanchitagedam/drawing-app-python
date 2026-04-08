import tkinter as tk
from tkinter import colorchooser
from PIL import Image
import os

# Create main window
root = tk.Tk()
root.title("Drawing App")
root.geometry("600x500")

# Create canvas
canvas = tk.Canvas(root, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

# Variables for drawing
last_x, last_y = None, None
color = "black"
brush_size = 3

# Draw function
def draw(event):
    global last_x, last_y
    if last_x is not None and last_y is not None:
        canvas.create_line(
            last_x, last_y,
            event.x, event.y,
            width=brush_size,
            fill=color
        )
    last_x = event.x
    last_y = event.y

# Reset mouse position
def reset(event):
    global last_x, last_y
    last_x, last_y = None, None

# Choose color function
def choose_color():
    global color
    selected_color = colorchooser.askcolor()
    if selected_color[1] is not None:
        color = selected_color[1]

# Clear canvas function
def clear_canvas():
    canvas.delete("all")

# Change brush size
def change_size(value):
    global brush_size
    brush_size = int(value)

# Use eraser
def use_eraser():
    global color
    color = "white"

# Use brush (choose color)
def use_brush():
    choose_color()

# Save drawing function (temporary PS deleted properly)
def save_drawing():
    root.update()

    temp_file = "temp_drawing.ps"
    # Save canvas as temporary PostScript
    canvas.postscript(file=temp_file, colormode='color')

    # Convert PostScript to PNG
    img = Image.open(temp_file)
    img.save("my_drawing.png")
    img.close()  # ensure file is closed before deleting temp

    # Remove temporary PostScript file
    if os.path.exists(temp_file):
        os.remove(temp_file)

    print("Drawing saved as my_drawing.png")

# Buttons
color_button = tk.Button(root, text="Choose Color 🎨", command=choose_color)
color_button.pack()

size_slider = tk.Scale(root, from_=1, to=10, orient="horizontal", label="Brush Size", command=change_size)
size_slider.pack()

eraser_button = tk.Button(root, text="Eraser ✏", command=use_eraser)
eraser_button.pack()

brush_button = tk.Button(root, text="Brush 🖌", command=use_brush)
brush_button.pack()

clear_button = tk.Button(root, text="Clear 🧽", command=clear_canvas)
clear_button.pack()

save_button = tk.Button(root, text="Save 💾", command=save_drawing)
save_button.pack()

# Mouse bindings
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", reset)

# Run window
root.mainloop()

