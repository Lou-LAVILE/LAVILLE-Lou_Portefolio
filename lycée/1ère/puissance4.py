from tkinter import *
from math import *
from time import *

def tab(): # remplis la liste case d'un tableau en deux dimension ( x , y )
    global tour
    tour = 'red'
    case.clear()
    for y in range(6):
        case.append([])
        for x in range(7):
            case[y].append('white')

def test_color(L,c,xy,d): # fonction récursive qui retourne le nombre d'élement d'une couleur c donnée dans une direction d'une liste L
        if xy[0]+d[0]>=0 and xy[1]+d[1]>=0 and xy[0]+d[0]<=len(L)-1 and xy[1]+d[1]<=len(L[0])-1:
            Y = xy[0]+d[0]
            X = xy[1]+d[1]
            if L[Y][X]==c:
                return test_color(L,c,[Y,X],d)+1
            else:
                return 0
        return 0

def test_pos(): # fonction qui test si 4 pions sont alignés
    global x, y, tour
    mouv = [(0,1),(1,0),(1,1),(-1,1)]
    for l in mouv:
        t = 1+test_color(case,tour,[y,x],l)+test_color(case,tour,[y,x],(-l[0],-l[1]))
        if t>=4:
            return True
    return False

def tour_e(): # fonction qui change le tour
    global tour
    if tour=='red':
        tour = 'yellow'
    else:
        tour = 'red'

def victoire(): # fonction qui gére la fenêtre de victoire
    def continuer(): # fonction du bouton continuer ( relance la fenêtre de jeu sans réinitialiser )
        win_v.destroy()
        tour_e()
        jeu()

    def reset_v(): # fonction du bouton reset de la fenêtre victoire ( relance la fenêtre de jeu en la réinitialiser )
        win_v.destroy()
        tab()
        jeu()

    global tour
    win_v=Tk()
    win_v.title("Victoire")

    zone_v = Frame(win_v, borderwidth=2, relief=GROOVE)
    zone_v.grid(padx=2, pady=2, column=2, row=1)

    texte = StringVar()
    texte.set(f"  Victoire de {tour}  ")
    z_texte = Label(zone_v, textvariable = texte).grid()

    Button(win_v,text=" continuer ", command=continuer).grid(column=1,row=2)
    Button(win_v,text=" recommencer ", command=reset_v).grid(column=2,row=2)
    Button(win_v,text="sortir", command=win_v.destroy).grid(column=3,row=2)
    win_v.mainloop()

def jeu(): # fonction qui gére la fenêtre de jeu ( puissance 4 )
    def tour_f(): # fini le tour
        global x, y, tour, act
        if test_pos():
            win.destroy()
            victoire()

        tour_e()
        zone_dessin.create_oval(t*3+center+bord,t*0+center+bord,t*4+center-bord,t*1+center-bord,fill=tour)
        act = True

    def placer_a(): # anime le placement du jeton
        global x, y, tour, act
        sleep(0.075)
        act = False
        if case[y][x] == 'white':
            zone_dessin.create_oval(t*x+center+bord, t*y+center+bord, t*(x+1)+center-bord, t*(y+1)+center-bord, fill="white", width=bord)
            y+=1
            zone_dessin.create_oval(t*x+center+bord, t*y+center+bord, t*(x+1)+center-bord, t*(y+1)+center-bord, fill=tour, width=bord)
            fact = 1/4
            zone_dessin.create_oval(t*3+center+bord*fact, t*0+center+bord*fact, t*4+center-bord*fact, t*1+center-bord*fact, fill="white", width=0)
            zone_dessin.create_oval(t*x+center+bord*fact, t*0+center+bord*fact, t*(x+1)+center-bord*fact, t*1+center-bord*fact, fill="white", width=0)
            if  y-1 == 5 or case[y][x] != 'white':
                y -= 1
                case[y][x] = tour
                tour_f()
                return
            win.after(5, placer_a)
        else:
            act = True

    def placer(event): # fonction qui place le jeton et test si un joueur gagne
        global x, y, tour
        if act:
            x, y = floor( (event.x-center)/t ), 0
            placer_a()

    def reset(): # fonction du bouton reset de la fenêtre de jeu ( relance la fenêtre de jeu en la réinitialiser )
        win.destroy()
        tab()
        jeu()

    global x, y, tour, act
    win=Tk()
    win.title("Puissance 4")

    cadre = 10
    dec = 10
    zone_dessin = Canvas(win,width=700+dec*2,height=700+dec*2,bg='white',bd=cadre,relief="ridge")
    zone_dessin.pack(side=RIGHT)

    bord = 3
    center = dec+cadre+bord/2
    t = 100
    for y in range(len(case)):
        for x in range(len(case[y])):
            zone_dessin.create_rectangle(t*x+center, t*(y+1)+center, t*(x+1)+center, t*(y+2)+center, width=bord, fill='blue')
            zone_dessin.create_oval(t*x+center+bord, t*(y+1)+center+bord, t*(x+1)+center-bord, t*(y+2)+center-bord, fill=case[y][x], width=bord)

    x, y = 3, 0
    act = True

    zone_dessin.create_oval(t*x+center+bord, t*y+center+bord, t*(x+1)+center-bord, t*(y+1)+center-bord, fill=tour)

    zone_dessin.bind("<Button-1>", placer)

    Button(win,text="recommencer",command=reset).pack()
    Button(win,text="sortir",command=win.destroy).pack()
    win.mainloop()

#initialisation du jeu
case = []
tab()
jeu()
