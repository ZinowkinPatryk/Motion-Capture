import cv2
from cvzone.PoseModule import PoseDetector
import keyboard
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from ffpyplayer.player import MediaPlayer
import numpy
import datetime
import time
import easygui

znak = "[]'; \n"
x = []
y = []
z = []
polaczenia = (
    (0, 1),
    (1, 2),
    (2, 3),
    (3, 7),
    (0, 4),
    (4, 5),
    (5, 6),
    (6, 8),
    (10, 9),
    # TUŁÓW
    (12, 11),
    (12, 24),
    (24, 23),
    (23, 11),
    (24, 26),
    (23, 25),
    # PONIŻEJ_KOLANA
    (26, 28),
    (25, 27),
    (27, 31),
    (27, 29),
    (29, 31),
    (28, 32),
    (28, 30),
    (30, 32),
    # RECE
    (11, 13),
    (13, 15),
    (15, 19),
    (19, 17),
    (12, 14),
    (14, 16),
    (16, 18),
    (16, 20),
    (18, 20),
)
color = (
    (1, 1, 1),
    (1, 1, 0),
    (0, 1, 0),
    (1, 0, 1),
    (0, 1, 1),
)
color_tekst = (
    (0, 0, 0, 0),
    (255, 0, 0, 0),
)
zmiana_koloru = 0
licznik_klasniec = 0
klask = False
tablicaWspolrzednych = []
wyjscie = 0
zapis = 0
help = 0

#SPRAWDZA CZY DOSZŁO DO KLASNIEĆ
def klaskanie():
    global klask, licznik_klasniec, zmiana_koloru
    if y[16] > y[5] + 0.1 and y[15] > y[2] + 0.1:
        if klask is False:
            if x[19] - x[20] < 0.1 and x[18] - x[17] < 0.1 and x[16] - x[17] < 0.1 and x[16] - x[15] < 0.12:
                licznik_klasniec += 1
                if licznik_klasniec == 3:
                    if zmiana_koloru ==  4:
                        zmiana_koloru = 0
                    else:
                        zmiana_koloru += 1
                    licznik_klasniec = 0
                klask = True
                print(licznik_klasniec)
        elif klask is True:
            if (x[19] - x[20] < 0.1 and x[18] - x[17] < 0.1 and x[16] - x[17] < 0.1 and x[16] - x[15] < 0.12) is False:
                klask = False

#NAGRYWANIE
def nagrywanie():
    global plik
    rok = datetime.date
    zm_pom = time.localtime()
    czas = str(zm_pom[3]) + "-" + str(zm_pom[4]) + "-" + str(zm_pom[5])
    data = r'zapissy/' + str(str(rok.today()) + "-" + str(czas))
    if zapis == 1:
        plik = open(data + ".txt", "w")

#PRZERABIANIE DO KAMERY
def przerabianie():
    for linia in tablicaWspolrzednych:
        linia = str(linia)
        for i in znak:
            linia = linia.replace(i, "")
        linia = linia.replace(",", ";")
        wiersz = (list(linia.split(";")))
        for i in range(0, len(wiersz), 4):
            a = int(wiersz[i])
            if a >= 0:
                x.append(int(wiersz[i + 1])/200)
                y.append(int(wiersz[i + 2])/200 * -1)
                z.append(int(wiersz[i + 3])/500)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw()
        if zapis == 1:
            if plik.closed is False:
                for i in range(len(x)):
                    plik.write(str(x[i]) + ";" + str(y[i]) + ";" + str(z[i]) + " ")
                plik.write("\n")
        klaskanie()
        drawText(700, 850, "NARGYWANIE")
        pygame.display.flip()
        x.clear()
        y.clear()
        z.clear()

#RYSUJE
def draw():
    glPointSize(6)
    glBegin(GL_POINTS)
    glColor(1, 0, 0)
    for polaczenie in polaczenia:
        for p in polaczenie:
            glVertex3d(x[p], y[p], z[p])
    glEnd()
    glBegin(GL_LINES)
    glColor(color[zmiana_koloru])
    for polaczenie in polaczenia:
        for p in polaczenie:
            glVertex3d(x[p], y[p], z[p])
    glEnd()

# GŁÓWNA CZĘŚĆ WYCHWYTYWANIA Z KAMERY
def kamera():
    global img
    detector = PoseDetector()
    film = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    pygame.init()
    window = (1000, 900)
    pygame.display.set_mode(window, DOUBLEBUF | OPENGL)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    gluPerspective(60, window[0]/window[1], 0.1, 30)
    glTranslate(-1, 0, -5)
    pygame.mouse.set_visible(True)
    obraz[button[0]:button[1], button[2]:button[3]] = 255
    obraz[button2[0]:button2[1], button2[2]:button2[3]] = 150
    obraz[button3[0]:button3[1], button3[2]:button3[3]] = 255
    cv2.putText(obraz, 'NAGRYWANIE', (60, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
    cv2.putText(obraz, 'WYJSCIE', (220, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
    cv2.putText(obraz, 'STOP NAGR', (150, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
    while True:
        cv2.imshow("miniMenu", obraz)
        cv2.waitKey(1)
        if wyjscie == 1:
            cv2.destroyAllWindows()
            pygame.quit()
            break
        sukces, img = film.read()
        if not sukces:
            break
        img = detector.findPose(img)
        cv2.imshow("kamera", img)
        cv2.setMouseCallback('miniMenu', miniMenu)
        lmList, bboxInfo = detector.findPosition(img)
        if bboxInfo:
            tablicaWspolrzednych.append(lmList)
        przerabianie()
        if keyboard.is_pressed("w"):
            glTranslate(0, 0, 0.25)
        if keyboard.is_pressed("s"):
            glTranslate(0, 0, -0.25)
        if keyboard.is_pressed("a"):
            glTranslate(-0.25, 0, 0)
        if keyboard.is_pressed("d"):
            glTranslate(0.25, 0, 0)
        if keyboard.is_pressed("r"):
            glTranslate(0, 0, -0.25)
        if keyboard.is_pressed("e"):
            glTranslate(0, 0, 0.25)
        # glRotatef(mouseMove[0]*0.1, 0.0, 1.0, 0.0)
        tablicaWspolrzednych.clear()

# # WŁĄCZA INTRO 1 - PRZY WYBRANIU KAMERY
def intro1():
    intro_video = r'intro\intro.mp4'
    video = cv2.VideoCapture(intro_video)
    player = MediaPlayer(intro_video)
    cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Video", 1000, 900)
    while True:
        grabbed, frame = video.read()
        audio_frame, val = player.get_frame()
        if not grabbed:
            break
        cv2.imshow("Video", frame)
        if val != 'eof' and audio_frame is not None:
            img, t = audio_frame
        cv2.waitKey(30)
        if keyboard.is_pressed("space"):
            cv2.destroyAllWindows()
            break
    cv2.destroyAllWindows()
# MENU PO MENU GŁÓWNYM WYBÓR MIĘDZY KAMERĄ OTWARZANIEM Z PLIKU ZMIENIA NAPIS
def MENU(event, x_button, y_button, flag, parametr):
    global help
    if event == cv2.EVENT_LBUTTONDOWN:
        if button[1] > y_button > button[0] and button[3] > x_button > button[2]:
            cv2.putText(obraz, 'START', (60, 43), cv2.FONT_HERSHEY_PLAIN, 1, 255)
            cv2.putText(obraz, 'WYJSC', (150, 43), cv2.FONT_HERSHEY_PLAIN, 1, 255)
            cv2.putText(obraz, 'KAMERA', (55, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
            cv2.putText(obraz, 'Z PLIKU', (150, 43), cv2.FONT_HERSHEY_PLAIN, 0.8, 0)
            help = 1
            cv2.imshow('MENU', obraz)
            cv2.setMouseCallback('MENU', menu2)
            cv2.waitKey(1)
        if button2[1] > y_button > button2[0] and button2[3] > x_button > button2[2]:
            cv2.destroyAllWindows()

#POZWALA WYSWIETLIC TEKST W OKNIE PYGAME | DZIAŁA PRZY WŁĄCZENIU NAGRYWANIA I WYŁĄCZENIU
def drawText(x, y, text):
    font = pygame.font.SysFont('arial', 40)
    textSurface = font.render(text, True, color_tekst[zapis]).convert_alpha()
    textData = pygame.image.tostring(textSurface, "RGBA", True)
    glWindowPos2d(x, y)
    glDrawPixels(textSurface.get_width(), textSurface.get_height(), GL_RGBA, GL_UNSIGNED_BYTE, textData)


# WŁĄCZA INTRO 2 - PRZY WYBRANIU OTWARZENIA Z PLIKU
def intro2():
    intro_video = r'intro\intro2.mp4'
    video = cv2.VideoCapture(intro_video)
    player = MediaPlayer(intro_video)
    cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Video", 1000, 900)
    while True:
        grabbed, frame = video.read()
        audio_frame, val = player.get_frame()
        if not grabbed:
            break
        cv2.imshow("Video", frame)
        if val != 'eof' and audio_frame is not None:
            img, t = audio_frame
        cv2.waitKey(30)
        if keyboard.is_pressed("space"):
            cv2.destroyAllWindows()
            break
    cv2.destroyAllWindows()

# GŁÓWNA CZĘŚĆ ZAJMUJĄCA SIĘ OBRÓBKĄ WSPÓŁRZEDNYCH I WYWOŁANIEM FUNCKJI DRAW
def rysowanie_zpliku():
    pom1 = 0
    for i in dane:
        pom1 += 1
    pom2 = 0
    # WYCIAGANIE Z PLIKU
    for linia in dane:
        pom2 += 1
        if pom2 == pom1:
            pom2 = 0
            break
        linia = linia[:-1]
        linia = linia.replace(";"," ")
        linia = linia.replace("'", " ")
        linia = linia.replace("\n", "")
        linia = linia.replace(" ", ",")
        wiersz = list(linia.split(","))
        for i in range(0, len(wiersz)-1, 3):
            x.append(float(wiersz[i]))
            y.append(float(wiersz[i+1]))
            z.append(float(wiersz[i+2]))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            # PAUZA
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    pauza()
            # SPRAWDZANIE CZY KLAWISZ JEST WCISNIETY I TRZYMANY
            wcisniete = pygame.key.get_pressed()
            if wcisniete[pygame.K_w]:
                glTranslatef(0, 0, 0.1)
            elif wcisniete[pygame.K_s]:
                glTranslatef(0, 0, -0.1)
            elif wcisniete[pygame.K_d]:
                glTranslatef(-0.1, 0, 0)
            elif wcisniete[pygame.K_a]:
                glTranslatef(0.1, 0, 0)
        # RYSOWANIE
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw()
        klaskanie()
        pygame.display.flip()
        pygame.time.wait(60)
        x.clear()
        y.clear()
        z.clear()

# SPRAWDZANIE CZY WYSTĄPI BŁĄD PRZY WYBORZE Z PLIKU
def wyrzucenie():
    global dane, obraz, button3, button4
    button3 = [25, 50, 50, 120]
    button4 = [25, 50, 150, 200]
    try:
        path = easygui.fileopenbox()
        plik = open(path, "r")
        dane = plik.readlines()
        plik.close()
    except TypeError:
        button3 = [25, 50, 50, 120]
        button4 = [25, 50, 150, 200]
        cv2.namedWindow('MENU2', cv2.WINDOW_NORMAL)
        cv2.resizeWindow("MENU2", 900, 500)
        cv2.setMouseCallback('MENU2', miniMenu2)
        obraz = numpy.zeros((80, 300), numpy.uint8)
        obraz[button3[0]:button3[1], button3[2]:button3[3]] = 255
        obraz[button4[0]:button4[1], button4[2]:button4[3]] = 255
        cv2.putText(obraz, 'PLIK', (60, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
        cv2.putText(obraz, 'WYJSC', (150, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
        cv2.putText(obraz, 'NALEZY WYBRAC PLIK Z FOLDERU ZAPISSY', (5, 10), cv2.FONT_HERSHEY_PLAIN, 0.8, 255)
        cv2.imshow('MENU2', obraz)
        cv2.waitKey(0)
    except UnicodeError:
        button3 = [25, 50, 50, 120]
        button4 = [25, 50, 150, 200]
        cv2.namedWindow('MENU2', cv2.WINDOW_NORMAL)
        cv2.resizeWindow("MENU2", 900, 500)
        cv2.setMouseCallback('MENU2', miniMenu2)
        obraz = numpy.zeros((80, 300), numpy.uint8)
        obraz[button3[0]:button3[1], button3[2]:button3[3]] = 255
        obraz[button4[0]:button4[1], button4[2]:button4[3]] = 255
        cv2.putText(obraz, 'PLIK', (60, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
        cv2.putText(obraz, 'WYJSC', (150, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
        cv2.putText(obraz, 'NALEZY WYBRAC PLIK Z FOLDERU ZAPISSY', (5, 10), cv2.FONT_HERSHEY_PLAIN, 0.8, 255)
        cv2.imshow('MENU2', obraz)
        cv2.waitKey(0)
    cv2.destroyAllWindows()


# PAUZA PRZY RYSOWANIU Z SPÓŁRZEDNYCH
def pauza():
    paused = True
    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = False

# MINIMENU GDY WYSTĄPIŁ BŁĄD PRZY OKNIE DIALOGOWYM
def miniMenu2(event, x_button, y_button, flag, parametr):
    global help
    if event == cv2.EVENT_LBUTTONDOWN:
        if button3[1] > y_button > button3[0] and button3[3] > x_button > button3[2]:
            help = False
            wyrzucenie()
        if button4[1] > y_button > button4[0] and button4[3] > x_button > button4[2]:
            help = True
            cv2.destroyAllWindows()

# MENU PO MENU GŁÓWNYM WYBÓR MIĘDZY KAMERĄ OTWARZANIEM Z PLIKU
def menu2(event, x_button, y_button, flag, parametr):
    if event == cv2.EVENT_LBUTTONDOWN:
        if button[1] > y_button > button[0] and button[3] > x_button > button[2]:
            cv2.destroyAllWindows()
            intro1()
            kamera()
        if button2[1] > y_button > button2[0] and button2[3] > x_button > button2[2]:
            cv2.destroyAllWindows()
            intro2()
            wyrzucenie()
            if help == False:
                cv2.destroyAllWindows()
                pygame.init()
                window = (1000, 900)
                pygame.display.set_mode(window, DOUBLEBUF | OPENGL)
                gluPerspective(60, window[0] / window[1], 0.1, 30)
                glTranslate(-1, 0, -5)
                while True:
                    rysowanie_zpliku()

# MENU PRZY KAMERZE OPCJE NAGRYWANIA, STOP NAGRYWANIA I WYJŚCIA
def miniMenu(event, x_button, y_button, flag, params):
    global wyjscie, zapis
    if event == cv2.EVENT_LBUTTONDOWN:
        if button[1] > y_button > button[0] and button[3] > x_button > button[2]:
            zapis = 1
            nagrywanie()
            obraz[button[0]:button[1], button[2]:button[3]] = 150
            obraz[button2[0]:button2[1], button2[2]:button2[3]] = 255
            cv2.putText(obraz, 'NAGRYWANIE', (60, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
            cv2.putText(obraz, 'STOP NAGR', (150, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
        if button2[1] > y_button > button2[0] and button2[3] > x_button > button2[2]:
            zapis = 0
            obraz[button[0]:button[1], button[2]:button[3]] = 255
            obraz[button2[0]:button2[1], button2[2]:button2[3]] = 150
            cv2.putText(obraz, 'NAGRYWANIE', (60, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
            cv2.putText(obraz, 'STOP NAGR', (150, 43), cv2.FONT_HERSHEY_PLAIN, 0.5, 0)
        if button3[1] > y_button > button3[0] and button3[3] > x_button > button3[2]:
            wyjscie += 1
            cv2.destroyAllWindows()


# y1, y2, x1, x2
# TWORZENIE MENU POCZĄTKOWE
button = [25, 50, 50, 120]
button2 = [25, 50, 150, 200]
button3 = [25, 50, 220, 300]
cv2.namedWindow('MENU', cv2.WINDOW_NORMAL)
cv2.resizeWindow("MENU", 900, 600)
cv2.setMouseCallback('MENU', MENU)
obraz = numpy.zeros((80, 300), numpy.uint8)
obraz[button[0]:button[1], button[2]:button[3]] = 255
obraz[button2[0]:button2[1], button2[2]:button2[3]] = 255
cv2.putText(obraz, 'START', (60, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
cv2.putText(obraz, 'WYJSCIE', (150, 43), cv2.FONT_HERSHEY_PLAIN, 1, 0)
cv2.imshow('MENU', obraz)
cv2.waitKey(0)
