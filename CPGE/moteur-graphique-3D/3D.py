# Créé par redwo, le 02/07/5025 en Python 3.7
import turtle
import keyboard
from time import*
from math import*

def void_obj(M):
    M_r = []
    for i in range(len(M)):
        M_r.append([0,0,0])
    return M_r

def rotat(L,angles):
    r0 = sqrt(L[0]**2+L[1]**2)
    r1 = sqrt(L[0]**2+L[1]**2)
    return [x(1-cos(angles[0])-cos(angles[1])),y(sin(angles[0])),z(1-cos(angles[0]))]

def sum_mat(M1, M2):
    rep = min( len(M1), len(M2) )
    M = []
    for i in range(rep):
        if type(M1[i])==type(M2[i]):
            if type(M1[i])!=list:
                M.append(M1[i]+M2[i])
            else:
                M.append(sum_mat(M1[i],M2[i]) )
    return M

def prod_mat(M1,M2):
    M = []
    for i1 in range(len(M1)):
        M.append([])
        for i2 in range(len(M2[0])):
            M[i1].append(0)
            for j1 in range(len(M1[i1])):
                M[i1][i2] += M1[i1][j1] * M2[j1][i2]
    return M

class Formes():
    def __init__(self, liens, points):
        self.points = points
        self.liens = liens

class Obj():
    def __init__(self, coor, forme, effect=[0,0,0]):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed("fastest")
        self.coor = coor
        self.points = forme.points
        self.liens = forme.liens
        self.pr_p = [[0,0] for i in range(len(self.points))]
        self.effect = effect
        print(self.effect)

    def project(self, surface, d, coor):
        print("project")
        for i in range(len(self.pr_p)):
            print((self.points[i],self.coor))
            p = sum_mat(self.points[i],self.coor)
            if p[1]-coor[1] > 0:
                self.pr_p[i][0] = d*(p[0]-coor[0]) / abs(p[1]-coor[1])
                self.pr_p[i][1] = d*(p[2]-coor[2]) / abs(p[1]-coor[1])
            #else:
                #self.pr_p[i] = [0,0]
            #print(self.pr_p[i])
        #print(" ")

    def get_pos(self, point):
        pos = [0,0,0]
        for i in range(3):
            pos[i] = self.coor[i]+point[i]
        return pos

    def update(self):
        self.coor = sum_mat(self.coor, self.effect)

    def draw_s(self):
        for i in range(len(self.liens)):
            for j in range(i,len(self.liens)):
                if self.liens[i][j]==1:
                    pos_j = self.get_pos(self.points[j])
                    pos_i = self.get_pos(self.points[i])
                    self.t.penup()
                    self.t.goto(pos_j[0]+pos_j[2]/2,pos_j[1]+pos_j[2]/2)
                    self.t.pendown()
                    self.t.goto(pos_i[0]+pos_i[2]/2,pos_i[1]+pos_i[2]/2)

    def draw(self):
        for i in range(len(self.liens)):
            for j in range(i,len(self.liens)):
                if self.liens[i][j]==1:
                    pos_j = self.pr_p[j]
                    pos_i = self.pr_p[i]
                    self.t.penup()
                    self.t.goto(pos_j[0],pos_j[1])
                    self.t.pendown()
                    self.t.goto(pos_i[0],pos_i[1])
        self.t.penup()


class Perso():
    def __init__(self, coor=[0,0,0], vitesse=10):
        self.coor = coor
        self.v = vitesse

    def mouv(self, mouv):
        for i in range(len(mouv)):
            self.coor[i] += mouv[i]*self.v

class Camera():
    def __init__(self, d=1, surface=[640,640]):
        self.d = d
        self.surface = surface
        self.rec = [0,0]
        self.get_rec()

    def get_rec(self):
        for i in range(len(self.surface)):
            self.rec[i] = self.surface[i] / (2*self.d)

class Game():
    def __init__(self, surface=[640,640]):
        self.screen = turtle.Screen()
        self.screen.setup(surface[0], surface[1])
        self.player = Perso([90,-20,50])
        self.camera = Camera(100)
        self.obj = [Obj([50,50,50], cube), Obj([100,100,100], triangle), Obj([150,50,50], cube), Obj([150,150,150], test, [10,10,10])]
        self.draw()

    def run(self):
        self.update()

        dep = [0,0,0]
        if keyboard.is_pressed("gauche"):
            dep[0] -= 1
        if keyboard.is_pressed("droite"):
            dep[0] += 1
        if keyboard.is_pressed("bas"):
            dep[1] -= 1
        if keyboard.is_pressed("haut"):
            dep[1] += 1
        if keyboard.is_pressed("-"):
            dep[2] -= 1
        if keyboard.is_pressed("+"):
            dep[2] += 1
        if dep != [0,0,0]:
            self.player.mouv(dep)
            self.draw()
            print(self.player.coor)
        keyboard.unhook_all()

    def update(self):
        for obj in self.obj:
            obj.update()

    def draw(self):
        self.screen.clear()
        self.screen.tracer(0, 0)
        for obj in self.obj:
            obj.project(self.camera.surface, self.camera.d, self.player.coor)
            obj.draw()
        self.screen.update()

test = Formes([
[1,1,1],
[1,1,1],
[1,1,1]],
[[0,0,0],[25,50,0],[50,0,50]])


cube = Formes([
[1,1,1,0,1,0,0,0],
[1,1,0,1,0,1,0,0],
[1,0,1,1,0,0,1,0],
[0,1,1,1,0,0,0,1],
[1,0,0,0,1,1,1,0],
[0,1,0,0,1,1,0,1],
[0,0,1,0,1,0,1,1],
[0,0,0,1,0,1,1,1]],
[[0,0,0],[50,0,0],[0,50,0],[50,50,0],[0,0,50],[50,0,50],[0,50,50],[50,50,50]])

triangle = Formes([
[1,1,1,1,1],
[1,1,1,1,0],
[1,1,1,0,1],
[1,1,0,1,1],
[1,0,1,1,1]],
[[25,25,50],[0,0,0],[50,0,0],[0,50,0],[50,50,0]])


game = Game()
start = time()
n = 10000
while n>=0:
    game.run()
    #n -= 1
    sleep(0.01)
end = time()
print(end-start)











