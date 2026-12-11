import math
from OpenGL.GL import *


def draw_garden():

    glDisable(GL_LIGHTING)

    # Dark studio floor
    glColor3f(0.008, 0.008, 0.012)

    glBegin(GL_QUADS)
    glVertex3f(-30, -3.85, -30)
    glVertex3f(30, -3.85, -30)
    glVertex3f(30, -3.85, 30)
    glVertex3f(-30, -3.85, 30)
    glEnd()

    # Subtle decorative rings
    glColor3f(0.16, 0.12, 0.13)
    glLineWidth(1.0)

    for radius in (1.25, 1.75, 2.25):

        glBegin(GL_LINE_LOOP)

        for i in range(120):
            angle = 2 * math.pi * i / 120

            glVertex3f(
                math.cos(angle) * radius,
                -3.835,
                math.sin(angle) * radius
            )

        glEnd()

    glEnable(GL_LIGHTING)