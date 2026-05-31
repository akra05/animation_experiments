import tkinter as tk
import math

WIDTH = 600
HEIGHT = 400
ROTATION_ANGLE = 1
FREQUENCY = 20
RADIUS_OF_ROTATION_POINT = 5 #px
FILL = 'white'

class Canvas:
    def __init__(self, width, height, rotation_angle, frequency,radius_of_rotation_point,fill):
        self.width = width
        self.height = height
        self.rotation_angle = rotation_angle
        self.frequency = frequency
        self.radius_of_rotation_point = radius_of_rotation_point
        self.fill = fill 

        self.root = tk.Tk()
        self.root.geometry(f'{self.width}x{self.height}')
        self.root.title('Canvas Demo')

        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg='black')
        self.canvas.pack(anchor=tk.CENTER, expand=True)

    def normalize(self,x,y):
        new_x = x*100 + self.width/2
        new_y = -y*100 + self.height/2
        return new_x, new_y

    def create_circle(self, x1, y1):
        radius = self.radius_of_rotation_point
        fill = self.fill
        new_x, new_y = self.normalize(x1,y1)
        self.canvas.create_oval(new_x-radius,new_y-radius,new_x+radius,new_y+radius, fill=fill)

    def rotate_point(self,x,y,iteration):
        
        angle = 2 * math.pi * iteration / 20
        x = math.cos(angle)
        y = math.sin(angle)
        self.create_circle(x,y)
    
    def animate_point(self,x,y,iteration=0):
        self.canvas.delete("all")
        self.rotate_point(x,y,iteration)
        self.root.after(self.frequency, lambda: self.animate_point(x,y,iteration+1))

def main():
    canvas = Canvas(WIDTH, HEIGHT, ROTATION_ANGLE, FREQUENCY,RADIUS_OF_ROTATION_POINT,FILL)
    canvas.animate_point(1,0)
    canvas.root.mainloop()

if __name__ == '__main__':
    main()

