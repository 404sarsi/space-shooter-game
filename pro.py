from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

ship_x = 220

bullet_x = 0
bullet_y = -100
bullet_active = False

enemies = []

for i in range(3):
    enemies.append({
        "x": random.randint(50, 450),
        "y": random.randint(400, 700)
    })

stars = []

for i in range(70):
    stars.append((
        random.randint(0, 500),
        random.randint(250, 500)
    ))

score = 0
game_over = False

def init():
    glClearColor(0, 0, 0.1, 1)
    gluOrtho2D(0, 500, 0, 500)

def draw_text(x, y, text):
    glRasterPos2f(x, y)

    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glBegin(GL_POLYGON)

    glColor3f(0.0, 0.0, 0.1)
    glVertex2f(0, 0)

    glColor3f(0.0, 0.0, 0.2)
    glVertex2f(500, 0)

    glColor3f(0.0, 0.0, 0.4)
    glVertex2f(500, 500)

    glColor3f(0.0, 0.0, 0.2)
    glVertex2f(0, 500)

    glEnd()

    glPointSize(2)

    glBegin(GL_POINTS)

    glColor3f(1, 1, 1)

    for star in stars:
        glVertex2f(star[0], star[1])

    glEnd()

    glColor3f(0, 1, 1)

    glBegin(GL_TRIANGLES)
    glVertex2f(ship_x, 20)
    glVertex2f(ship_x + 40, 20)
    glVertex2f(ship_x + 20, 70)
    glEnd()

    if bullet_active:
        glColor3f(1, 1, 0)

        glBegin(GL_POLYGON)
        glVertex2f(bullet_x, bullet_y)
        glVertex2f(bullet_x + 5, bullet_y)
        glVertex2f(bullet_x + 5, bullet_y + 20)
        glVertex2f(bullet_x, bullet_y + 20)
        glEnd()

    glColor3f(1, 0, 0)

    for enemy in enemies:

        glBegin(GL_POLYGON)
        glVertex2f(enemy["x"], enemy["y"])
        glVertex2f(enemy["x"] + 40, enemy["y"])
        glVertex2f(enemy["x"] + 40, enemy["y"] + 40)
        glVertex2f(enemy["x"], enemy["y"] + 40)
        glEnd()

    glColor3f(1, 1, 1)
    draw_text(10, 470, f"Score: {score}")

    if game_over:
        glColor3f(1, 0, 0)
        draw_text(180, 250, "GAME OVER")

    glutSwapBuffers()

def update(value):
    global bullet_y, bullet_active
    global score, game_over

    if not game_over:

        
        if bullet_active:
            bullet_y += 10

            if bullet_y > 500:
                bullet_active = False

        
        for enemy in enemies:

            enemy["y"] -= 2

           
            if (bullet_active and
                enemy["x"] < bullet_x < enemy["x"] + 40 and
                enemy["y"] < bullet_y < enemy["y"] + 40):

                score += 1

                enemy["x"] = random.randint(50, 450)
                enemy["y"] = random.randint(500, 700)

                bullet_active = False

           
            if enemy["y"] < 0:
                game_over = True

    glutPostRedisplay()
    glutTimerFunc(16, update, 0)

def keyboard(key, x, y):
    global bullet_x, bullet_y, bullet_active

   
    if key == b' ' and not bullet_active:
        bullet_x = ship_x + 18
        bullet_y = 70
        bullet_active = True

def special_keys(key, x, y):
    global ship_x

    if key == GLUT_KEY_LEFT:
        ship_x -= 20

    elif key == GLUT_KEY_RIGHT:
        ship_x += 20

   
    if ship_x < 0:
        ship_x = 0

    if ship_x > 460:
        ship_x = 460

def main():
    glutInit()

    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)

    glutInitWindowSize(700, 700)

    glutCreateWindow(b"Space Shooter Game")

    init()

    glutDisplayFunc(display)

    glutKeyboardFunc(keyboard)

    glutSpecialFunc(special_keys)

    glutTimerFunc(0, update, 0)

    glutMainLoop()

main()