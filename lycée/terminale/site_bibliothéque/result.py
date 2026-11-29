# coding: utf-8

import cgi
import cgitb
import sqlite3

def moyenne(L): # prend comme paramètre L une liste d'éléments ( ex: [a,b] )
    som = 0
    for l in L:
        som += int(l)
    return round(som/len(L)) # renvoie la moyenne pondérée

def conv_text(L): # converti une liste en texte
    if len(L)==1:
        return str(L[0])
    else:
        return ",".join(L)

def join(L,text,n=0): # renvoie une liste en un texte encadrer par un texte voulu
    conv = ""
    if n == len(text)-1:
        for l in L:
            conv += text[n][0]+str(l)+text[n][1]
        return conv
    else:
        for l in L:
            conv += str(text[n][0]+join(l,text,n+1)+text[n][1])
        return conv

def col_select(): # renvoie les colonnes du tableau selectionner
    col_s = []
    for col in n_col:
        col_s.append(col_t[col])
    return col_s

def SQL_select(): # renvoie la commande pour recupérer des enregistrement de la table LIVRES
    col_s = ",".join(col_select())
    return f"""
SELECT {col_s} FROM LIVRES
"""

def SQL_WHERE(): # renvoie la commande pour ajouter des condtions à la requête SQL
    rech_SQL = []
    for i in range(len(rech)-1):
        if rech[i] != None:
            rech_SQL.append(f"""
{col_t[i]}="{rech[i]}"
""")

    if rech_SQL != []:
        rech_SQL = " AND ".join(rech_SQL)
        return f"""
WHERE {rech_SQL}
"""
    return ""

def SQL_ORDER(): # renvoie la commande pour trier les enregistrements
    return f"""
ORDER BY {tri} ASC,{tri_int[0]} {tri_int[1]}
"""

def SQL_EXE(SQL): # prend un texte ( reqête SQL ) comme paramètre
    cur.execute(SQL)
    rows = cur.fetchall()
    return rows # renvoie la liste des données demander à partir de la requête SQL

def html_SQL(L): # prend une liste comme paramètre
    t1 = ["<td>","</td>"]
    t2 = ["""
    <tbody>
        <tr>
""","""
        </tr>
    </tbody>
"""]
    html_f=f"""
<table>
    <caption>
        LIVRES
    </caption>
    <thead>
        <tr>{join(col_select(),[t1])}
        </tr>
    </thead>
{join(L,[t2,t1])}
</table>
"""
    return (html_f) # renvoie le code html pour afficher le tableau


try:
    col_t = ["titre","serie","auteur","date","note","ajouter_par"]

    print("Content-type: text/html; charset=utf-8\n")

    # Nous créons un objet de type "connection" (conn) qui va nous permettre d'interagir avec la base de données "baseDonnees.db"
    conn = sqlite3.connect('data/biblioteque.db')

    #Nous créons ensuite un objet de type "cursor" à partir de l'objet de type "connection". Cet objet de type "cursor" va nous permettre de manipuler la base de données et d'obtenir des résultats lorsque nous effectuerons des requêtes.
    cur = conn.cursor()

    # Création d'une table nommée LIVRES
    # Cette table contient 6 attributs : titre (type texte), serie (type texte), auteur (type texte), date (type entier), note (type entier) et ajouter_par (type texte).
    cur.execute("CREATE TABLE IF NOT EXISTS LIVRES(titre TEXT, serie TEXT, auteur TEXT, date INT, note INT, ajouter_par TEXT)")
    # Création d'une table nommée NOTE
    # Cette table contient 3 attributs : titre (type texte), utilisateur (type liste), note (type liste)
    cur.execute("CREATE TABLE IF NOT EXISTS NOTE(titre TEXT, utilisateur TUPLE, note TUPLE)")

    cgitb.enable()
    form = cgi.FieldStorage ()

    # récupération des données envoyées
    username = form.getvalue ("username")
    tri = form.getvalue ("tri")
    tri_int = form.getvalue ("tri_int")
    titre = form.getvalue ("titre")
    serie = form.getvalue ("serie")
    auteur = form.getvalue ("auteur")
    date = form.getvalue ("date")
    note = form.getvalue ("note")
    m_note = form.getvalue ("m_note")
    n_titre = form.getvalue ("n_titre")
    rech = form.getvalue ("r_titre"), form.getvalue ("r_serie"), form.getvalue ("r_auteur"), form.getvalue ("r_date"), form.getvalue ("r_note"), form.getvalue ("r_ajouter_par")

    if username == None:
        username = "Anonyme"
    if tri == None:
        tri = "titre"
    if tri_int == None:
        tri_int = ("note","DESC")
    else:
        tri_int = eval(tri_int)

    # actualisation de la base de données

    # test
    n_col = [0]
    L = []
    for l in SQL_EXE(SQL_select()):
        L.append(l[0])

    if not(titre==None or serie==None or auteur==None or date==None or note==None or L.count(titre)>0) and 0<=int(note)<=10:
        # ajout d'un livre
        cur.execute(f"""
INSERT INTO LIVRES(titre,serie,auteur,date,note,ajouter_par)
VALUES ("{titre}","{serie}","{auteur}","{date}",{note},"{username}")""")
        cur.execute(f"""
INSERT INTO NOTE(titre,utilisateur,note)
VALUES ("{titre}","{username}",{note})""")


    # acualistion d'une note
    if not(m_note==None or n_titre==None) and 0<=int(m_note)<=10:
        cur.execute(f"""SELECT utilisateur FROM NOTE WHERE titre="{n_titre}" """)
        L_u=cur.fetchall()[0][0].split(",")
        cur.execute(f"""SELECT note FROM NOTE WHERE titre="{n_titre}" """)
        L_n=str(cur.fetchall()[0][0]).split(",")
        if L_u.count(username)>=1:
            L_n[L_u.index(username)] = str(m_note)
        else:
            L_u.append(username)
            L_n.append(m_note)
        cur.execute(f"""UPDATE LIVRES SET note={moyenne(L_n)} WHERE titre="{n_titre}" """)
        cur.execute(f"""UPDATE NOTE SET utilisateur="{conv_text(L_u)}" WHERE titre="{n_titre}" """)
        cur.execute(f"""UPDATE NOTE SET note="{conv_text(L_n)}" WHERE titre="{n_titre}" """)

    # code html pour les échanges de données
    note=""
    for l in SQL_EXE(SQL_select()) :
        note+=join([l[0]],[[f"""<option value="{l[0]}">""","</option>"]])

    html = f"""<!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title> Mon programme de resultat </title>
        <link rel="stylesheet" type="text/css" href="css/result.css">
    </head>
    <body>
        <h1> Page de resultats </h1>
        <h3>Bonjour {username} </h3>
        <form>
            <p>
                nom utilisateur : <input type ="text" name="username"></br>
                <br>tri par :
                <select name="tri" id="tri">
            		<option value="titre">titre</option>
                    <option value="serie">serie</option>
            		<option value="auteur">auteur</option>
            		<option value="ajouter_par">ajouter par</option>
            	</select>
                <select name="tri_int" id="tri_int">
            		<option value=("note","DESC")>note +/-</option>
            		<option value=("note","ASC")>note -/+</option>
                    <option value=("date","DESC")>date +/-</option>
            		<option value=("date","ASC")>date -/+</option>
            	</select></br>
                <br>barre de recherche ( titre, serie, auteur, date, note, ajouter_par ) :
                <br><input type ="text" name="r_titre"><input type ="text" name="r_serie"><input type ="text" name="r_auteur"><input type ="int" name="r_date"><input type ="int" name="r_note"><input type ="text" name="r_ajouter_par"></br>
                <br>ajout de livre (titre, serie, auteur, date, note ) :
                <br><input type="text" name="titre"><input type="text" name="serie"><input type="text" name="auteur"><input type="int" name="date"><input type="int" name="note"></br>
                <br>noter un livre ( [0:10] ) :
                <select name="n_titre" id="n_titre" type ="str">
                    {note}
            	</select>
                <input type ="int" name="m_note"></br>
                <br><input type="submit" value="actualiser"></br>
            </p>
        </form>
    """
    print (html)

    data = (1, username )
    n_col = [0,1,2,3,4,5]
    # affichage du tableau
    print(html_SQL(SQL_EXE(SQL_select()+SQL_WHERE()+SQL_ORDER())))

    # Pour exécuter les requêtes, il est nécessaire d'appliquerla méthode "commit" à l'objet de type "connection".
    conn.commit()

except sqlite3.OperationalError:
    print('Erreur la table existe déjà')
except Exception as e:
    print("Erreur")
    conn.rollback()

finally:
    # Avant de terminer le programme, il nécessaire de "fermer" l'objet de type "cursor" et l'objet de type "connection".
    cur.close()
    conn.close()

html = """
        </br>
    </body>
</html>
"""
print (html)
