import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from math import*

#permittivité magnétique dans le vide
mu0 = 1.256*10**(-6)

#caractéristique de l'objet et ses actions
class Obj:
    def __init__(o, pos, mass):
        o.pos = [pos]   #position en m
        o.mass = mass   #masse en kg

    #déplacement de l'objet
    def mouv(o, dz):
        o.pos.append(o.pos[-1] + dz)

#caractéristique de la bobine et ses actions
class Bob:
    def __init__(b, pos, n, l, r, i):
        b.pos = pos
        b.n = n
        b.l = l
        b.r = r
        b.i = [i]

    #cacule du champ magnétique créé par la bobine à une distance z
    def calc_B(b, z):
        theta2 = atan(s.bob.r/(s.bob.l+s.pos_obj()))
        theta1 = atan(s.bob.r/s.pos_obj() - theta2)
        B = mu0*s.bob.i[-1]*s.bob.n/(2*s.bob.l) * (cos(theta2) - cos(theta1) )
        print( "champs magnétique :",  B)
        return B

    #modification de l'intensité dans la bobine
    def ch_int(b,err):
        b.i.append(b.i[-1]+err)
        if b.i[-1]>2:
            b.i[-1] = 2
        if b.i[-1]<0:
            b.i[-1] = 0
        return b.i[-1]

#caractéristique du système et ses actions
class Sys:
    def __init__(s, obj, bob, pid):
        s.obj = obj
        s.bob = bob
        s.pid = pid

    #renvoie la distance de l'objet par rapport à la bobine en m
    def pos_obj(s):
        return abs(s.bob.pos-s.obj.pos[-1])

    #calcule la force d'attraction magnétique subit par l'objet en N
    def f_mag(s):
        #print( "formule 1 :", 2.92*10**(-5)*( (s.bob.i[-1]**2)/s.pos_obj()**2) )
        return 2.92*10**(-5)*( (s.bob.i[-1]**2)/s.pos_obj()**2)

    #calcule la force d'attraction de pesanteur en N
    def f_grav(s):
        return s.obj.mass*9.81

    """
    def f_to_I(s,f):
        return sqrt(f/(s.pos_obj()**2*2.92*10**(-5)))
    """

    #renvoie l'écart entre la position de l'objet et sa position voulue
    def err1(s):
        return (s.pid.pos_v-s.obj.pos[-1])

    """
    def err2(s):
        return s.f_grav()-s.f_mag()
    """

    #calcule de l'erreur et son enregistrement
    def err(s):
        m_err = s.err1()
        return m_err

    #renvoie la valeur d'asservicement du PID
    def c_pid(s):
        s.pid.e.append(s.err())
        return s.pid.calc()

#caractéristique du PID et ses actions
class PID:
    def __init__(r, K, tau, e_i, pos_v):
        r.K = K
        r.tau = tau
        r.pos_v = pos_v
        r.e = [e_i]
        r.e_int = 0
        r.P = [e_i]
        r.I = [e_i]
        r.D = [e_i]

    #calcule de la valeur de PID
    def calc(r):
        r.P.append(r.K[0]*r.e[-1])
        r.e_int += (r.tau)*(r.e[-1])
        r.I.append(r.K[1]*r.e_int)
        r.D.append(r.K[2]*(r.e[-1]-r.e[-2])/r.tau)
        return r.P[-1] + r.I[-1] + r.D[-1]

def main():
    tau = 10**(-3)  #écart entre deux mesures en secondes
    pos_v = 0.185   #position voulue

    #initialisation des paramètres du système
    pos_bos = 0.20
    bo = Bob(pos_bos,10**3,1000,0.05,2)                                  # pos, n, l, r,
    ob = Obj(pos_bos-3*10**(-2), 0.010)                                   # pos, mass
    pid = PID( [10, 1.8 , 1.4], tau, (pos_v-ob.pos[-1]), pos_v)

    sys = Sys(ob, bo, pid)

    #boucle de rétroaction
    t = 0
    while abs(sys.obj.pos[-1])<=sys.bob.pos and t<=5:
        t += tau
        F = sys.f_mag() - sys.f_grav()
        dz = F/sys.obj.mass*tau**2
        sys.obj.mouv(dz)
        val_PID = sys.c_pid()
        i = sys.bob.ch_int(val_PID)
        #print(sys.obj.pos[-1], i)

    #affichage du graphique de la position de l'objet en fonction du temps
    plt.plot([tau*i for i in range(len(sys.obj.pos))], sys.obj.pos)

    plt.title("PID")
    plt.xlabel("t (s)")
    plt.ylabel("z (m)")
    plt.grid(True)
    plt.legend()
    plt.show()

    #affichage du graphique de l'intensité de la bobine en fonction du temps
    plt.plot([tau*i for i in range(len(sys.bob.i))], sys.bob.i)
    plt.title("PID")
    plt.xlabel("t (s)")
    plt.ylabel("i (A)")
    plt.grid(True)
    plt.legend()
    plt.show()

main()

