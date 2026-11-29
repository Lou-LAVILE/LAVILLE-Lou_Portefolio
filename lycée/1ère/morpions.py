from tkinter import *

def blue() : # fenêtre de victoire du bleue
    zone_dessin.create_rectangle(0,0,100000,1000000,fill='black')

    zone_dessin.create_rectangle(330,100,380,500,fill='blue')
    zone_dessin.create_rectangle(330,450,450,500,fill='blue')

    zone_dessin.create_rectangle(540,100,630,500,fill='blue')
    zone_dessin.create_rectangle(540,100,750,200,fill='blue')
    zone_dessin.create_rectangle(540,250,700,350,fill='blue')
    zone_dessin.create_rectangle(540,400,750,500,fill='blue')

    zone_dessin.create_rectangle(100,100,250,300,fill='blue')
    zone_dessin.create_oval(200,100,300,300,fill='blue')
    zone_dessin.create_oval(140,120,250,280,fill='black')
    zone_dessin.create_rectangle(100,300,300,500,fill='blue')
    zone_dessin.create_oval(250,300,350,500,fill='blue')
    zone_dessin.create_oval(140,320,300,480,fill='black')

    zone_dessin.create_oval(400,300,600,500,fill='blue')
    zone_dessin.create_rectangle(400,100,600,400,fill='blue')
    zone_dessin.create_oval(450,350,550,450,fill='black')
    zone_dessin.create_rectangle(450,100,550,400,fill='black')

    zone_dessin.create_rectangle(100,600,150,800,fill='yellow')
    zone_dessin.create_rectangle(200,600,250,800,fill='yellow')
    zone_dessin.create_rectangle(300,600,350,800,fill='yellow')
    zone_dessin.create_rectangle(100,750,350,800,fill='yellow')

    zone_dessin.create_rectangle(400,600,450,650,fill='yellow')
    zone_dessin.create_rectangle(400,670,450,800,fill='yellow')

    zone_dessin.create_rectangle(500,600,550,800,fill='yellow')
    zone_dessin.create_rectangle(550,600,600,650,fill='yellow')
    zone_dessin.create_rectangle(580,640,630,690,fill='yellow')
    zone_dessin.create_rectangle(620,680,670,730,fill='yellow')
    zone_dessin.create_rectangle(650,720,700,770,fill='yellow')
    zone_dessin.create_rectangle(690,600,740,800,fill='yellow')

def purple() : # fenêtre de victoire du violet
    zone_dessin.create_rectangle(0,0,100000,1000000,fill='black')

    zone_dessin.create_oval(200,300,400,500,fill='purple')
    zone_dessin.create_rectangle(200,100,400,400,fill='purple')
    zone_dessin.create_oval(250,350,350,450,fill='black')
    zone_dessin.create_rectangle(250,100,350,400,fill='black')

    zone_dessin.create_rectangle(100,100,150,500,fill='purple')
    zone_dessin.create_oval(200,100,300,250,fill='purple')
    zone_dessin.create_rectangle(100,100,250,250,fill='purple')
    zone_dessin.create_oval(150,125,250,225,fill='black')

    zone_dessin.create_rectangle(400,100,450,500,fill='purple')
    zone_dessin.create_oval(500,100,600,250,fill='purple')
    zone_dessin.create_rectangle(400,100,550,250,fill='purple')
    zone_dessin.create_oval(450,125,550,225,fill='black')
    zone_dessin.create_rectangle(450,250,500,350,fill='purple')
    zone_dessin.create_rectangle(500,350,550,450,fill='purple')
    zone_dessin.create_rectangle(550,450,600,500,fill='purple')

    zone_dessin.create_rectangle(570,100,630,500,fill='purple')
    zone_dessin.create_oval(670,100,770,250,fill='purple')
    zone_dessin.create_rectangle(570,100,720,250,fill='purple')
    zone_dessin.create_oval(630,125,730,225,fill='black')

    zone_dessin.create_rectangle(100,600,150,800,fill='yellow')
    zone_dessin.create_rectangle(200,600,250,800,fill='yellow')
    zone_dessin.create_rectangle(300,600,350,800,fill='yellow')
    zone_dessin.create_rectangle(100,750,350,800,fill='yellow')

    zone_dessin.create_rectangle(400,600,450,650,fill='yellow')
    zone_dessin.create_rectangle(400,670,450,800,fill='yellow')

    zone_dessin.create_rectangle(500,600,550,800,fill='yellow')
    zone_dessin.create_rectangle(550,600,600,650,fill='yellow')
    zone_dessin.create_rectangle(580,640,630,690,fill='yellow')
    zone_dessin.create_rectangle(620,680,670,730,fill='yellow')
    zone_dessin.create_rectangle(650,720,700,770,fill='yellow')
    zone_dessin.create_rectangle(690,600,740,800,fill='yellow')

def test_color(L,c,xy,d): # fonction récursive qui retourne le nombre d'élement d'une couleur c donnée dans une direction d'une liste L
        if xy[0]+d[0]>=0 and xy[1]+d[1]>=0 and xy[0]+d[0]<=len(L)-1 and xy[1]+d[1]<=len(L[0])-1:
            Y = xy[0]+d[0]
            X = xy[1]+d[1]
            if L[Y][X]==c:
                return test_color(L,c,[Y,X],d)+1
            else:
                return 0
        return 0

def vic(): # fonction qui test si 3 pions sont alignés
    global x, y, joueur
    mouv = [(0,1),(1,0),(1,1),(-1,1)]
    for l in mouv:
        t = 1+test_color(tab,joueur,[y,x],l)+test_color(tab,joueur,[y,x],(-l[0],-l[1]))
        if t>=3:
            return True
    return False

def egalite():
    for y in tab:
        for x in y:
            if x=='white':
                return
    res()

def vide(): # test si il y a un pion à la position
    global x, y, bord, ecart
    if tab[y][x]=='white':
        zone_dessin.create_oval(bord*x+2*ecart,bord*y+2*ecart,bord*(x+1)-2*ecart,bord*(y+1)-2*ecart, fill='green')
    else:
        zone_dessin.create_oval(bord*x+2*ecart,bord*y+2*ecart,bord*(x+1)-2*ecart,bord*(y+1)-2*ecart, fill='red')
    zone_dessin.create_oval(bord*x+1.8*ecart,bord*y+1.8*ecart,bord*(x+1)-1.8*ecart,bord*(y+1)-1.8*ecart, fill=joueur)

def tour(): # change de joueur
    global x, y, bord, ecart, joueur
    if joueur == 'purple':
        joueur = 'blue'
    else:
        joueur = 'purple'

    x=y=0
    vide()

def dep(event): # décale le jeton
    global x, y, bord, ecart
    if p:
        zone_dessin.create_oval(bord*x+ecart,bord*y+ecart,bord*(x+1)-ecart,bord*(y+1)-ecart, fill=tab[y][x])
        key = event.keysym
        if key == "Up":
            y -= 1
            if y < 0 :
                y = 2
        if key == "Down":
            y += 1
            if y > 2 :
                y = 0
        if key == "Left":
            x -= 1
            if x < 0 :
                x = 2
        if key == "Right":
            x += 1
            if x > 2 :
                x = 0
        vide()

def confirmer(): # bouton pour placer son jeton
    global x, y, bord, ecart, joueur, p
    if p:
        if tab[y][x] == 'white':
            tab[y][x] = joueur
            egalite()
            if vic():
                p = False
                exec(f"{joueur}()")
            else:
                zone_dessin.create_oval(bord*x+ecart,bord*y+ecart,bord*(x+1)-ecart,bord*(y+1)-ecart, fill=joueur)
                tour()

def res(): # bouton pour relancer une partie
    global x, y, bord, ecart, joueur, p
    tab.clear()
    for Y1 in range(3):
        tab.append([])
        for X1 in range(3):
            tab[Y1].append('white')
            zone_dessin.create_rectangle(bord*X1,bord*Y1,bord*(X1+1),bord*(Y1+1),width=2, fill='grey')
            zone_dessin.create_oval(bord*X1+ecart,bord*Y1+ecart,bord*(X1+1)-ecart,bord*(Y1+1)-ecart, fill='white')
    joueur = 'purple'
    p = True
    tour()

#-------------------------------------------------------------------------

win=Tk()
win.title("Morpions")

ecart = 90
bord = 280
zone_dessin = Canvas(win,width=bord*3,height=bord*3)
zone_dessin.pack(side=RIGHT)

tab = []
x=y=0
joueur = 'purple'
p = True
res()

btn = Button(win, text='')
btn.bind("<Key>", dep)

Button(win,text="Confirmer",command=confirmer).pack()
Button(win,text="Recommencer",command=res).pack()
Button(win,text="Sortir",command=win.destroy).pack()

btn.focus()
btn.pack(expand=True)
win.mainloop()