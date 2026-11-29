# Créé par lavillel, le 09/01/2024 en Python 3.7
from copy import deepcopy
from math import *
from time import *
from random import*
from tkinter import *

def aff_lab(L): # affiche la liste sous forme de labyrinthe ( prend comme paramètre L une liste )
    for l in L:
        print(l)

def lab_perf(L): # fonction qui retourne si le labyrinthe est parfait ( prend comme paramètre L une liste )
    num = L[0][0]
    for y in L:
        for x in y:
            if num != x:
                return False
    return True

def lab_remp(L,r_num,num): # fonction qui remplace les numéros num d'une liste L par le numéro r_num ( prend comme paramètre L une liste, r_num et num des entiers )
    for x in range(len(L)):
        for y in range(len(L[0])):
            if  L[x][y] == num:
                L[x][y] = r_num
    return L # retourne la liste modifier

def lab_fus(L): # créé un labyrinthe à partir d'une liste de zone relier ( prend comme paramètre L une liste )
    lab = []
    # créé un tableau rempli de zéro
    for x in range(len(L)*2+1):
        lab.append([])
        for y in range(len(L[0])*2+1):
            lab[x].append(0)

    # rempli les zones du labyrinthe en noir
    for x in range(len(L)):
        for y in range(len(L[0])):
            lab[x*2+1][y*2+1]= 1
            for i in range(len(di)):
                if L[x][y][i] == 1:
                    lab[x*2+1+di[i][0]][y*2+1+di[i][1]] = L[x][y][i]
    return(lab) # retourne le labyrinthe créé

def c_lab(X,Y): # créé un labyrinthe de dimension X, Y ( prend comme paramètre X et Y des entiers )
    lab = []
    lab_m = []
    # créé les deux partis du labyrinthe ( lab remplis d'entier [0:nombre de case], lab_m remplis des listes représantant les murs )
    for x in range(X):
        lab.append([])
        lab_m.append([])
        for y in range(Y):
            lab[x].append(x*Y+y)
            lab_m[x].append([0,0,0,0])

    # créé les ouverture du labyrinthe
    while not(lab_perf(lab)):
        x = randint(0,X-1)
        y = randint(0,Y-1)
        d = randint(0,3)
        if 0 <= x+di[d][0] < X and 0 <= y+di[d][1] < Y:
            if lab[x][y] != lab[x+di[d][0]][y+di[d][1]]:
                lab_m[x][y][d] = 1
                lab_remp(lab,lab[x][y],lab[x+di[d][0]][y+di[d][1]])
    return lab_fus(lab_m) # renvoie le labyrinthe à parir de la liste des ouvertures

def des_lab(): # dessine le labyrinthe
    global laby
    zone_dessin.create_rectangle(cad+r*(-1), cad+r*(-1), cad+r*(len(laby)+1), cad+r*(len(laby[0])+1), fill='white', width=0)
    for x in range(len(laby)):
        for y in range(len(laby[x])):
            if laby[x][y] == 0:
                zone_dessin.create_rectangle(cad_x+r*(x), cad_y+r*(y), cad_x+r*(x+1), cad_y+r*(y+1), fill='black', width=0)

def voisins(T,p): # fonction qui renvoie les cases accessibles à coté d'un case p ( prend comme paramètre T une liste, p un tuple )
    T = deepcopy(T)
    V = []
    x, y = p[0],p[1]
    for i in (1,-1):
        if 0 <= x+i < len(T):
            if T[x+i][y] == 1:
                V.append( (x+i, y) )
        if 0 <= y+i < len(T[0]):
            if T[x][y+i] == 1:
                V.append( (x, y+i) )
    return V # renvoie une liste des cases accessibles

def r_lab(T,p1,p2): # fonction qui trouve le chemin pour aller d'un point p1 à un point p2 ( prend comme paramètre T une liste
    T = deepcopy(laby)
    L = [p1]
    while L[-1] != p2:
        T[L[-1][0]][L[-1][1]] = -1
        if len(voisins(T,L[-1])) > 0:
            L.append(voisins(T,L[-1])[0])
        else:
            L.pop()
    return L # renvoie la liste du chemin

def dep(): # montre le chemin parcouru pour aller d'un point 1 à un point 2
    global L, r, act
    sleep(0.05)
    act = False
    if len(L)>1:
        zone_dessin.create_rectangle(cad_x+r*(L[0][0]), cad_y+r*(L[0][1]), cad_x+r*(L[0][0]+1), cad_y+r*(L[0][1]+1), fill='#BB88A5', width=0)
        L = L[1:len(L)]
        zone_dessin.create_rectangle(cad_x+r*(L[0][0]), cad_y+r*(L[0][1]), cad_x+r*(L[0][0]+1), cad_y+r*(L[0][1]+1), fill=c, width=0)
        win.after(5, dep)
    else:
        act = True

def p_lab(): # montre le fonction de l'agorithme de résolution du labyrinthe
    global p1, p2, c, T, L, act
    act = False
    if L[-1] != p2:
        sleep(0.05)
        zone_dessin.create_rectangle(cad_x+r*(L[-1][0]), cad_y+r*(L[-1][1]), cad_x+r*(L[-1][0]+1), cad_y+r*(L[-1][1]+1), fill='#BBAAA5', width=0)
        T[L[-1][0]][L[-1][1]] = -1
        if len(voisins(T,L[-1])) > 0:
            L.append(voisins(T,L[-1])[0])
        else:
            L.pop()
        zone_dessin.create_rectangle(cad_x+r*(L[-1][0]), cad_y+r*(L[-1][1]), cad_x+r*(L[-1][0]+1), cad_y+r*(L[-1][1]+1), fill=c, width=0)
        win.after(5, p_lab)
    else:
        act = True

def lab(): # créé un nouveau labyrinthe
    global laby, xy, c, act
    if act:
        act = False
        c = 'red'
        xy = (1, 0)
        laby = c_lab(int(len(laby)/2), int(len(laby[0])/2))
        laby[1][0] = 1
        laby[len(laby)-2][len(laby[0])-1] = 1

        L, l = len(laby), len(laby[0])
        zone_dessin.create_rectangle(cad_x, cad_y, cad_x+L*r, cad_y+l*r, fill='white', width=0)
        des_lab()
        act = True

def res(): # montre la résolution d'un labyrinthe
    global p1, p2, T, L, xy
    if act:
        p1 = (1, 0)
        p2 = (len(laby)-2, len(laby[0])-1)
        T = deepcopy(laby)
        L = [p1]
        des_lab()
        p_lab()
        xy = p2

def mouv(event): # fonction qui montre le chemin le plus court vers le clique
    global L, xy, xy_c, laby
    if act:
        xy_c = (floor( (event.x-cad_x)/r ), floor( (event.y-cad_y)/r ))
        if laby[xy_c[0]][xy_c[1]] == 1:
            L = r_lab(laby, xy, xy_c)
            dep()
            xy = xy_c

def centrer():
    global cad_x, cad_y, r
    cad_x = cad_y = cad
    r = t
    des_lab()


def cam(event): # décale la caméra en fonction de la touche appuyer
    global cad_x, cad_y, r
    key = event.keysym
    if key == "Up":
        cad_y += r
    if key == "Down":
        cad_y -= r
    if key == "Left":
        cad_x += r
    if key == "Right":
        cad_x -= r
    if key == "plus":
        r += t
    if key == "minus":
        if r > 0:
            r -= t
    des_lab()

act = True
L_xy = (int(input(" Longeur ")), int(input(" largeur ")))
di = [(0,-1),(1,0),(0,1),(-1,0)]

win=Tk()
win.title("labyrinthe")

laby = c_lab(L_xy[0], L_xy[1])
laby[1][0] = 1
laby[len(laby)-2][len(laby[0])-1] = 1

cad_x = cad_y = cad = 10
r = t = 10
L, l = len(laby), len(laby[0])

zone_dessin = Canvas(win,width=L*r,height=l*r,bg='white',bd=cad,relief="ridge")
zone_dessin.pack(side=RIGHT)

lab()
btn = Button(win, text='')
zone_dessin.bind('<Button-1>', mouv)
btn.bind("<Key>", cam)

Button(win,text="labyrinthe",command=lab).pack()
Button(win,text="resolution",command=res).pack()
Button(win,text="centrer",command=centrer).pack()
Button(win,text="sortir",command=win.destroy).pack()

btn.focus()
btn.pack(expand=True)
win.mainloop()