from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random

# # --------------------------------------------------------------#
# # PRESSING D CHANGES SKY COLOR TO WHITE (D FOR DAY)
# # PRESSING N CHANGES SKY COLOR TO BLACK (N FOR NIGHT)

# # RIGHT ARROW KEY BENDS RAIN ANGLE TO THE RIGHT
# # LEFT ARROW KEY BENDS RAIN ANGLE TO THE LEFT
# # --------------------------------------------------------------#

W_Width, W_Height = 1000, 550

# sky color properties
sky_color = [0, 0, 0]
sky_color_changed = [0, 0, 0]
color_change_speed = 0.001

# raindrop properties
rain_angle = 0
rain_angle_changed = 0
angle_bend_per_step = 10
maximum_angle = 50

def trees():
    t_width = W_Width // 20
    top_y = 400
    base_y = 320
    
    for i in range(20):
        top_x = i * t_width + t_width // 2
        left_x = top_x - t_width // 2
        right_x = top_x + t_width // 2
    
        glBegin(GL_TRIANGLES)
        glColor3f(1, 1, 0)
        glVertex2f(top_x, top_y)
        glColor3f(0, 1, 0)
        glVertex2f(left_x, base_y)   
        glVertex2f(right_x, base_y)
        glEnd()

def ground():

    glBegin(GL_TRIANGLES)
    glColor3f(0.5, 0.4, 0.2)
    # lower triangle
    glVertex2f(0, 0)
    glVertex2f(W_Width, 0)
    glVertex2f(W_Width, 400)
    # upper triangle
    glVertex2f(0, 0)
    glVertex2f(W_Width, 400)
    glVertex2f(0, 400)
    
    glEnd()

def color_changing_sky():
    global sky_color, sky_color_changed, color_change_speed
    
    for i in range(3):
        if sky_color[i] < sky_color_changed[i]:
            sky_color[i] += color_change_speed
            if sky_color[i] > sky_color_changed[i]:
                sky_color[i] = sky_color_changed[i]
        elif sky_color[i] > sky_color_changed[i]:
            sky_color[i] -= color_change_speed
            if sky_color[i] < sky_color_changed[i]:
                sky_color[i] = sky_color_changed[i]               
    
    glBegin(GL_TRIANGLES)
    glColor3f(*sky_color)
    # lower triangle
    glVertex2f(0, 400)
    glVertex2f(W_Width, 400)
    glVertex2f(W_Width, W_Height)
    # upper triangle
    glVertex2f(0, 400)
    glVertex2f(W_Width, W_Height)
    glVertex2f(0, W_Height)
    
    glEnd()
    glutPostRedisplay()
    
def house_roof():
    glBegin(GL_TRIANGLES)
    glColor3f(0.46, 0, 0.78)
    glVertex2f((W_Width // 2 - 180), 340)
    glVertex2f(W_Width // 2 + 180, 340)
    glVertex2f(W_Width // 2, 420)
    glEnd()   
    
def wall():
    glBegin(GL_TRIANGLES)
    glColor3f(1, 1, 1)
    # lower triangle
    glVertex2f((W_Width // 2 - 150), 240)
    glVertex2f((W_Width // 2 + 150), 240)
    glVertex2f((W_Width // 2 + 150), 340)
    # upper triangle
    glVertex2f((W_Width // 2 - 150), 240)
    glVertex2f((W_Width // 2 + 150), 340)
    glVertex2f((W_Width // 2 - 150), 340)  
    glEnd()
    
def door():
    glBegin(GL_TRIANGLES)
    glColor3f(0, 0.5, 1)
    # lower triangle
    glVertex2f((W_Width // 2 - 25), 240)
    glVertex2f((W_Width // 2 + 25), 240)
    glVertex2f((W_Width // 2 + 25), 320)
    # upper triangle
    glVertex2f((W_Width // 2 - 25), 240)
    glVertex2f((W_Width // 2 + 25), 320)
    glVertex2f((W_Width // 2 - 25), 320)  
    glEnd()
    
def windows():
    glBegin(GL_TRIANGLES)
    glColor3f(0, 0.5, 1)
    # left window
    # lower triangle
    glVertex2f((W_Width // 2 - 100), 280)
    glVertex2f((W_Width // 2 - 60), 280)
    glVertex2f((W_Width // 2 - 60), 320)
    # upper triangle
    glVertex2f((W_Width // 2 - 100), 280)
    glVertex2f((W_Width // 2 - 60), 320)
    glVertex2f((W_Width // 2 - 100), 320)  
    
    # right window
    # lower triangle
    glVertex2f((W_Width // 2 + 60), 280)
    glVertex2f((W_Width // 2 + 100), 280)
    glVertex2f((W_Width // 2 + 100), 320)
    # upper triangle
    glVertex2f((W_Width // 2 + 60), 280)
    glVertex2f((W_Width // 2 + 100), 320)
    glVertex2f((W_Width // 2 + 60), 320)  
    
    glEnd()    
    
def grils():
    glBegin(GL_LINES)
    glColor3f(0, 0, 0)
    # left window
    # x axis
    glVertex2f((W_Width // 2 - 100), 300)
    glVertex2f((W_Width // 2 - 60), 300)
    # y axis
    glVertex2f((W_Width // 2 - 80), 280)
    glVertex2f((W_Width // 2 - 80), 320)
    
    # right window
    # x axis
    glVertex2f((W_Width // 2 + 60), 300)
    glVertex2f((W_Width // 2 + 100), 300)
    # y axis
    glVertex2f((W_Width // 2 + 80), 280)
    glVertex2f((W_Width // 2 + 80), 320)
    
    glEnd()
    
def rain_drops():
    length = 30
    for i in range(300):
        x_0 = random.randint(0, W_Width)
        y_0 = random.randint(0, W_Height)
        angle_in_radian = math.radians(rain_angle + rain_angle_changed)
        x_1 = length * math.sin(angle_in_radian)
        y_1 = length * math.cos(angle_in_radian)
        
        glBegin(GL_LINES)
        glColor3f(0.7, 0.7, 1.0)
        glVertex2f(x_0, y_0)
        glVertex2f(x_0 + x_1, y_0 + y_1)
        glEnd()
    glutPostRedisplay()    

def keyboardListener(key, x, y):
    global sky_color_changed
    if key == b'd':
        sky_color_changed = [1, 1, 1]
    elif key == b'n':
        sky_color_changed = [0, 0, 0]   
    
def specialKeyboardListener(key, x, y):    
    global rain_angle_changed, maximum_angle, angle_bend_per_step
    if key == GLUT_KEY_RIGHT:
        rain_angle_changed -= angle_bend_per_step
        if rain_angle_changed < -maximum_angle:
            rain_angle_changed = -maximum_angle
    elif key == GLUT_KEY_LEFT:
        rain_angle_changed += angle_bend_per_step
        if rain_angle_changed > maximum_angle:
            rain_angle_changed = maximum_angle
                    
def iterate():
    glViewport(0, 0, W_Width, W_Height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, W_Width, 0.0, W_Height, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    color_changing_sky()
    ground()
    trees()
    house_roof()
    wall()
    door()
    windows()
    grils()
    rain_drops()
    glutSwapBuffers()
    

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA | GLUT_DEPTH)
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"A House in Rainfall")
glutDisplayFunc(showScreen)
glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyboardListener)
glutIdleFunc(showScreen)

glutMainLoop()