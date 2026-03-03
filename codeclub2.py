import tkinter as tk
import math

def draw_glow_polygon(canvas, points, base_color, glow_color, core_color):
    # Simulates a neon glow by stacking lines of decreasing thickness
    canvas.create_polygon(points, outline=base_color, width=12, fill="", joinstyle=tk.ROUND)
    canvas.create_polygon(points, outline=glow_color, width=6, fill="", joinstyle=tk.ROUND)
    canvas.create_polygon(points, outline=core_color, width=2, fill="", joinstyle=tk.ROUND)

def generate_logo():
    root = tk.Tk()
    root.title("Project: Cyber-Core Identity")
    root.geometry("600x600")
    root.configure(bg="#07070B")
    root.resizable(False, False)

    canvas = tk.Canvas(root, width=600, height=600, bg="#07070B", highlightthickness=0)
    canvas.pack()

    

    # . Draw Mathematical Orbital Rings (Data Streams)
    center_x, center_y = 300, 280
    for i in range(0, 360, 15):
        angle = math.radians(i)
        # Inner dashed orbital
        x1 = center_x + 140 * math.cos(angle)
        y1 = center_y + 140 * math.sin(angle)
        x2 = center_x + 150 * math.cos(angle + 0.2)
        y2 = center_y + 150 * math.sin(angle + 0.2)
        canvas.create_line(x1, y1, x2, y2, fill="#00E5FF", width=2, capstyle=tk.ROUND)
        
        # Outer faint orbital
        x3 = center_x + 180 * math.cos(angle)
        y3 = center_y + 180 * math.sin(angle)
        canvas.create_oval(x3-1, y3-1, x3+1, y3+1, fill="#FF0055", outline="")

    # . Draw Cyber-Geometric Overlapping Core
    # Triangle 1 (Upward - Innovation) - Neon Cyan
    tri1_points = [
        center_x, center_y - 110,
        center_x - 95, center_y + 65,
        center_x + 95, center_y + 65
    ]
    draw_glow_polygon(canvas, tri1_points, "#003344", "#0088AA", "#00FFFF")

    # Triangle 2 (Downward - Foundation) - Neon Magenta
    tri2_points = [
        center_x, center_y + 110,
        center_x - 95, center_y - 65,
        center_x + 95, center_y - 65
    ]
    draw_glow_polygon(canvas, tri2_points, "#440022", "#AA0055", "#FF0077")

    # . Integrate Coding Symbols
    # Left & Right Curly Braces
    canvas.create_text(center_x - 130, center_y, text="{", font=("Courier", 80, "bold"), fill="#2A2D43")
    canvas.create_text(center_x + 130, center_y, text="}", font=("Courier", 80, "bold"), fill="#2A2D43")

    # Central Core Symbol
    canvas.create_text(center_x, center_y, text="</>", font=("Courier", 42, "bold"), fill="#FFFFFF")

    # . Modern Typography / Branding
    # Main Title
    canvas.create_text(
        center_x, 480, 
        text="C O D I N G   C L U B", 
        font=("Verdana", 22, "bold"), 
        fill="#FFFFFF"
    )
    
    # Subtitle / Motto
    canvas.create_text(
        center_x, 520, 
        text="[ INNOVATE :: CREATE :: DEVELOP ]", 
        font=("Consolas", 10), 
        fill="#00E5FF"
    )

    # . Auto-Export Vector File (Can be converted to PNG)
    canvas.update()
    try:
        canvas.postscript(file="cyber_core_logo.eps", colormode="color")
    except Exception:
        pass

    root.mainloop()

if __name__ == "__main__":
    generate_logo()
