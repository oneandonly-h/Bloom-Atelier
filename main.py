
import math
import os
import random
import pygame
from OpenGL.GL import *
from OpenGL.GLU import *

from settings import WIDTH, HEIGHT, FPS, WINDOW_TITLE, BACKGROUND, CAMERA_DISTANCE
from flowers import build_flower
from garden import draw_garden


def compile_flower(meshes, beads):
    """Compile flower geometry once for faster rendering."""

    flower_list = glGenLists(1)
    glNewList(flower_list, GL_COMPILE)

    for verts, norms, cols in meshes:
        glBegin(GL_TRIANGLES)

        for p, n, c in zip(verts, norms, cols):
            glColor3f(*c)
            glNormal3f(*n)
            glVertex3f(*p)

        glEnd()

    quad = gluNewQuadric()

    for x, y, z, radius in beads:
        glPushMatrix()
        glTranslatef(x, y, z)
        glColor3f(0.78, 0.57, 0.24)
        gluSphere(quad, radius, 8, 6)
        glPopMatrix()

    gluDeleteQuadric(quad)

    glEndList()
    return flower_list


def setup_lighting():
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)
    glShadeModel(GL_SMOOTH)

    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_LIGHT1)

    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

    glLightModelfv(GL_LIGHT_MODEL_AMBIENT, (0.52, 0.49, 0.45, 1.0))

    glLightfv(GL_LIGHT0, GL_POSITION, (-4.0, 7.0, 8.0, 1.0))
    glLightfv(GL_LIGHT0, GL_DIFFUSE, (0.95, 0.88, 0.80, 1.0))
    glLightfv(GL_LIGHT0, GL_SPECULAR, (0.30, 0.27, 0.24, 1.0))

    glLightfv(GL_LIGHT1, GL_POSITION, (5.0, 2.0, -5.0, 1.0))
    glLightfv(GL_LIGHT1, GL_DIFFUSE, (0.30, 0.34, 0.40, 1.0))

    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, (0.18, 0.16, 0.15, 1.0))
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 22.0)


def save_screenshot():
    width, height = pygame.display.get_surface().get_size()

    pixels = glReadPixels(
        0, 0, width, height, GL_RGB, GL_UNSIGNED_BYTE
    )

    image = pygame.image.fromstring(pixels, (width, height), "RGB")
    image = pygame.transform.flip(image, False, True)

    name = f"bloom_atelier_{pygame.time.get_ticks()}.png"
    pygame.image.save(image, name)

    print(f"Screenshot saved: {os.path.abspath(name)}")


def main():
    pygame.init()

    pygame.display.gl_set_attribute(pygame.GL_DOUBLEBUFFER, 1)
    pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)
    pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLEBUFFERS, 1)
    pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLESAMPLES, 4)

    flags = pygame.OPENGL | pygame.DOUBLEBUF | pygame.RESIZABLE

    try:
        pygame.display.set_mode((WIDTH, HEIGHT), flags)
    except pygame.error:
        pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLEBUFFERS, 0)
        pygame.display.gl_set_attribute(pygame.GL_MULTISAMPLESAMPLES, 0)
        pygame.display.set_mode((WIDTH, HEIGHT), flags)

    pygame.display.set_caption(WINDOW_TITLE)

    glClearColor(*BACKGROUND, 1.0)
    setup_lighting()

    yaw = 0.0
    pitch = 12.0
    distance = CAMERA_DISTANCE

    dragging = False
    paused = False

    palette_index = 0
    palettes = ("blush", "ivory", "berry")

    seed = random.randint(0, 999999)

    meshes, beads = build_flower(seed, palettes[palette_index])
    flower_list = compile_flower(meshes, beads)

    clock = pygame.time.Clock()
    running = True

    while running:

        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_SPACE:
                    paused = not paused

                elif event.key == pygame.K_r:
                    seed = random.randint(0, 999999)
                    meshes, beads = build_flower(seed, palettes[palette_index])

                    glDeleteLists(flower_list, 1)
                    flower_list = compile_flower(meshes, beads)

                elif event.key in (pygame.K_1, pygame.K_2, pygame.K_3):
                    palette_index = event.key - pygame.K_1

                    meshes, beads = build_flower(
                        seed, palettes[palette_index]
                    )

                    glDeleteLists(flower_list, 1)
                    flower_list = compile_flower(meshes, beads)

                elif event.key == pygame.K_s:
                    save_screenshot()

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    dragging = True

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    dragging = False

            elif event.type == pygame.MOUSEMOTION and dragging:
                yaw += event.rel[0] * 0.55
                pitch = max(-65.0, min(65.0, pitch + event.rel[1] * 0.45))

            elif event.type == pygame.MOUSEWHEEL:
                distance = max(7.0, min(22.0, distance - event.y * 0.55))

            elif event.type == pygame.VIDEORESIZE:
                glViewport(0, 0, event.w, event.h)

        if not paused and not dragging:
            yaw += 18.0 * dt

        width, height = pygame.display.get_surface().get_size()

        glViewport(0, 0, width, height)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        gluPerspective(
            38.0,
            max(width, 1) / max(height, 1),
            0.1,
            100.0
        )

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        gluLookAt(
            0.0, 1.0, distance,
            0.0, -0.2, 0.0,
            0.0, 1.0, 0.0
        )

        draw_garden()

        glPushMatrix()

        glRotatef(pitch, 1.0, 0.0, 0.0)
        glRotatef(yaw, 0.0, 1.0, 0.0)

        glCallList(flower_list)

        glPopMatrix()

        pygame.display.flip()

    glDeleteLists(flower_list, 1)
    pygame.quit()


if __name__ == "__main__":
    main()
