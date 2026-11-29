import asyncio
import discord
from discord.ext import commands
from discord.utils import get
#from discord_slash import SlashCommand
from time import*
from random import*
from pickle import *

def checkFileExistance(filePath): # prend filePath ( str ) un chemin vers un fichier et test si ce fichier existe
    try:
        with open(filePath, "r") as f:
            return True
    except FileNotFoundError as e:
        return False
    except IOError as e:
        return False

def checkTime():
    threading.Timer(1, checkTime).start()

    temps = gmtime(time())
    current_time = strftime("%X", temps)

    if(current_time == '00:00:00'):
        print("c'est l'heure de dormir")

def conv_text_bin(texte):
    binaire = ""
    for t in texte:
        binaire += f"{ord(t):08b} "
    return binaire

def conv_bin_int10(chain_bin):
    n = 0
    le = len(chain_bin)-1
    for i in range(le):
        n += int(chain_bin[le-i])*2**i
    return n

def conv_int10_bin(n):
    binn = "{0:b}".format(n)
    return "0"+binn

def conv_bin_text(chain_bin):
    text = ""
    t = ""
    for i in chain_bin:
        if i == " ":
            text += chr( conv_bin_int10(t) )
            t = ""
        else:
            t += i
    return text

def chiffre_xor(chain_bin, clef_bin):
    le_chain = len(chain_bin)-1
    le_bin = len(clef_bin)-1
    n_chain = 0
    n_clef = 0
    chiffre = ""
    while n_chain <= le_chain:
        if chain_bin[n_chain] == " ":
            chiffre += " "
        else:
            if clef_bin[n_clef%le_bin] == " ":
                n_clef += 1
            chiffre += str( abs( int(chain_bin[n_chain])-int(clef_bin[n_clef%le_bin]) ) )
            n_clef += 1
        n_chain += 1
    return chiffre

def save(file, var):
    name = open(f"save/{file}","wb")
    dump(var, name)
    name.close()
def open_f(file):
    name = open(f"save/{file}","rb")
    var = load(name)
    name.close()
    return var

def test_text(t):
    for ti in t:
        if 65<=ord(ti)<=122:
            return False
    return True

def back_up():
    save("counting", count)
    save("mot", d_mot)
    save("membre", d_membre)

def load_var(membre):
    global count, d_mot, d_membre, d_temps
    file = "save/counting"
    if checkFileExistance(file):
        count = open_f("counting")
    else:
        count = [0, 0, None]
        save("counting", count)

    file = "save/mot"
    if checkFileExistance(file):
        d_mot = open_f("mot")
    else:
        d_mot = {}
        save("mot", d_mot)

    file = "save/temps"
    if checkFileExistance(file):
        d_temps = open_f("temps")
    else:
        d_temps = {5:[time()],50:[time()],500:[time()]}
        save("temps", d_temps)

    file = "save/membre"
    if checkFileExistance(file):
        d_membre = open_f("membre")
    else:
        d_membre = {}
        for mem in membre:
            d_membre[mem.display_name] = {"name":mem.display_name, "nbr_quoi":0}
        save("membre", d_membre)

d_PiPo = {"quoi":"feur", "oui":"fit", "basse":"thon", "chat":"peau", "dynamite":"namite", "discothéque":"scothéque", "cristaline":"staline", "pris":"on", "ah":"bh",
"disfonctionnement":"fonctionnement","toi":"ture","teint":"ture","tôt":"mate"}

file = "save/TOKEN"
if checkFileExistance(file):
    TOKEN = open_f("TOKEN")

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

async def clock_Top():
    channel = bot.get_channel(1249394919009947801)
    msg = await(channel.fetch_message(1249395197985558641))
    while True:
        await msg.edit(content=await act_Top(len(bot.get_guild(800319787392827433).members)))
        await asyncio.sleep(10)


async def act_Top(limit):
    L = []
    for cle,valu in d_membre.items():
        if "pièces" in d_membre[cle].keys():
            pièces = d_membre[cle]["pièces"]
            n = 0
            while n<len(L) and pièces<L[n][1]:
                n += 1
            L.insert(n,(cle, pièces))
    t = ""
    for l in L[0:limit]:
        t += f"{l[0]} : {l[1]} :coin:\n"
    return t

@bot.event
async def on_ready():
    await bot.wait_until_ready()
    print("Le bot est prêt !")
    members = bot.get_guild(800319787392827433).members
    load_var(members)
    await bot.tree.sync()
    await clock_Top()

@bot.event
async def on_member_join(member):
    general_channel = bot.get_channel(800319906275917824)
    if not(member.display_name in d_membre.keys()):
        d_membre[member.display_name] = {"name":member.display_name, "nbr_quoi":0}
        save("membre", d_membre)
    await general_channel.send(f"🎆 🎆 🎆  Bienvenue sur le serveur {member.display_name} ! 🎆 🎆 🎆 ")

@bot.event
async def on_message(msg):
    global count, d_mot, d_membre
    mes = msg.content
    guild = msg.guild
    author = msg.author.name
    if author in d_membre.keys():
        if "pièces" in d_membre[author].keys() and d_membre[author]["pièces"] > 0:
            d_membre[author]["pièces"] += 1
        else:
            d_membre[author]["pièces"] = 1
            if "patates" in d_membre[author].keys():
                d_membre[author]["patates"] += 1
            else:
                d_membre[author]["patates"] = 1
    else:
        d_membre[author] = {"name":author, "nbr_quoi":0 , "pièces":1}
    save("membre", d_membre)

    if str(msg.channel) == "counting":
        try:
            mes_c = int(mes)
            if author == count[2]:
                await msg.channel.send(f"vous ne pouvez pas jouer 2 fois de suite {author}")
            elif  mes_c == count[1]:
                if count[0] < count[1]+1:
                    count[0] = count[1]
                    d_membre[author]["pièces"] += 1
                    await msg.add_reaction(bot.get_emoji(1242940083494195310))
                else:
                    await msg.add_reaction("✅")
                count = [count[0], count[1]+1, author]
            else:
                d_membre[author]["pièces"] -= count[1]
                await msg.channel.send(f"nombre incorect, recommencer à zéro \n {author} à perdu {count[1]} :coin: \n")
                count = [count[0], 0, None]
                await msg.add_reaction("🟥")

            save("counting", count)
        except ValueError:
            pass

    roles = msg.author.roles
    t_role = get(guild.roles, id=1331307944087912468)
    if not(t_role in roles):
        for cle,val in d_PiPo.items():
            if cle in mes.lower() and test_text(mes[mes.lower().find(cle)+len(cle):len(mes)]):
                if cle == "quoi":
                    d_membre[author]["nbr_quoi"] += 1
                    role = get(guild.roles, id=1243679200410468402)
                    for mem in role.members:
                        if d_membre[author]["nbr_quoi"] > d_membre[mem.display_name]["nbr_quoi"]:
                            role = get(guild.roles, id=1247953907326648361)
                            await msg.author.add_roles(role)
                            await mem.remove_roles(role)
                if cle.upper() in mes:
                    await msg.channel.send(f"{val.upper()} !!!")
                else:
                    await msg.channel.send(f"{val} 👌")

    if author != "magic":
        Lt = [""]
        for ti in mes:
            if ti == " " or ti == "\n":
                if Lt[-1][0:4] == "http":
                    Lt.pop()
                Lt.append("")
            else:
                Lt[-1] += str(ti)
        if Lt[-1][0:4] == "http":
            Lt.pop()
        for l in Lt:
            if l in d_mot.keys():
                d_mot[l] += 1
            else:
                d_mot[l] = 1
        save("mot", d_mot)

    await bot.process_commands(msg)

@bot.tree.command(name="counting", description='affiche valeurs counting')
async def Counting(ctx):
    await ctx.response.send_message(f"record : {count[0]}\n"+f"nombre : {count[1]}\n"+f"par : {count[2]}")

@bot.tree.command(name="set_counting", description='affiche valeurs counting')
async def Set_counting(ctx, nbr:int):
    global count
    count = [count[0], int(nbr), ctx.user.name]
    save("counting", count)
    await ctx.response.send_message(f"nombre mis à : {nbr}")

@bot.tree.command(name="stat_mot", description='affiche les mots utilisés apparu plus de fois que la limite')
async def Stat_mot(ctx, limit:int=0):
    t = "   mot   |   nbr de fois   \n"
    d = dict( sorted(d_mot.items(), key=lambda item: item[1], reverse=True ) )
    save("mot", d)
    for cle,valu in d.items():
        if valu>int(limit):
            t += f"{cle} : {valu}\n"
    await ctx.response.send_message(f"mots utilisés plus de {limit} fois")
    for n in range(len(t)//2000):
        await ctx.followup.send(t[n*2000:(n+1)*2000])
    await ctx.followup.send(t[-(len(t)%2000):len(t)])

@bot.tree.command(name="membre", description='affiche tous les membres')
async def Membre(ctx):
    t = ""
    for mem in ctx.guild.members:
        t += f"{mem.display_name}\n"
    await ctx.response.send_message(t)

@bot.tree.command(name="top", description='affiche les n membres les plus riches')
async def Top(ctx, limit:int=3):
    nbr_membre = len(ctx.guild.members)
    if limit=="all" or int(limit)>nbr_membre:
        limit = nbr_membre
    else:
        limit = int(limit)
    await act_Top(limit)
    await ctx.response.send_message(await act_Top(limit))

@bot.tree.command(name="info_membre", description="affiche tous les infos d'un membres")
async def Info_Membre(ctx, membre:discord.Member=None):
    if membre==None:
        membre = ctx.user.name
    else:
        membre = membre.name

    if membre in d_membre.keys():
        t = ""
        for cle,valu in d_membre[membre].items():
            valu = str(valu)
            if cle=="pièces":
                valu += " :coin:"
            if cle=="patates":
                valu += " 🥔"
            t += f"{cle} : {valu}\n"
        await ctx.response.send_message(t)
    else:
        await ctx.response.send_message(f"aucun membre {membre} dans le serveur")

@bot.tree.command(name="give", description="donne x pièces à un membre du seveur")
async def Give(ctx, membre:discord.Member, montant:int):
    montant = int(montant)
    membre = membre.name
    if membre==ctx.user.name=="redwolf_040":
        d_membre[membre]["pièces"] += montant
        save("membre", d_membre)
    if membre in d_membre.keys():
        if d_membre[ctx.user.name]["pièces"] > montant and montant > 0:
            d_membre[membre]["pièces"] += montant
            d_membre[ctx.user.name]["pièces"] -= montant
            save("membre", d_membre)
            await ctx.response.send_message(f"vous avez donnez {montant} :coin: à {membre}")
        else:
            await ctx.response.send_message(f"vous ne pouvez pas donnez {montant} :coin:")
    else:
        await ctx.response.send_message(f"aucun membre {membre} dans le serveur")

@bot.tree.command(name="give_all", description="donne x pièces à tout les membre du seveur")
async def Give_all(ctx, montant:int):
    montant = int(montant)
    for membre in d_membre.keys():
        if "pièces" in d_membre[membre].keys():
            d_membre[membre]["pièces"] += montant
    save("membre", d_membre)
    await ctx.response.send_message(f"vous avez donnez {montant} :coin: à tout les membres du serveur")

@bot.tree.command(name="crypt_xor", description="crypte ou décripte le message grâce à une clé")
async def Crypt_xor(ctx, msg_id:int, cle:str):
    msg = await ctx.channel.fetch_message(msg_id)
    mes = conv_text_bin(msg.content)
    cle = conv_text_bin(cle)
    await ctx.response.send_message( conv_bin_text( chiffre_xor(mes, cle) ) )
    await msg.delete()

@bot.tree.command(name="loto", description="lance une partie de loto")
async def Loto(ctx):
    symbole = "🍕🍔🍟🌭🥓🧇🥞🧈🍞🥐🥨🥯🌯🌮🥪🥙🧀🥖🍖🍗🥩🍠🥟🥠🍤🍣🦪🍛🍚🍙🍘🍥🍰🎂🍪🍩🍧🍦🥝🍈🍉🍊🍋🍌🍍🥭🍎🌽🍆🍅🍓🍒🍑🍐🍏🌶🍄🥑🥒🥬🥦🥔🧄"
    author = ctx.user.name

    if author in spam:
        await ctx.response.send_message(f"{author} veuillez attendre que la commande soit fini")
    else:
        if d_membre[author]["pièces"]<1:
            await ctx.response.send_message(f"{author} vous n'avvez pas assez de pièces pour participer")
        else:
            spam.append(author)
            L = []
            text = ""
            for i in range(4):
                L.append(symbole[randint(0,len(symbole)-1)])
                text += str(L[-1])
                if len(L)>1:
                    await ctx.edit_original_response(content=text)
                else:
                    await ctx.response.send_message(text)
            pièce = 0
            while L != []:
                sym = L[0]
                n = L.count(sym)
                if n != 1:
                    pièce += 5*10**(n-2)
                for i in range(n):
                    L.remove(sym)
            if pièce == 0:
                pièce -= 1
                await ctx.edit_original_response(content=text+f"\n**vous avez perdu {abs(pièce)} :coin: **\n")
            else:
                await ctx.edit_original_response(content=text+f"\n**vous avez gagné {pièce} :coin: **\n")
            if n == 4:
                await ctx.edit_original_response(content=text+f"\n**bingo !!! 🎉✨✨🎉**\n")
                role = get(ctx.guild.roles, id=1247953907326648361)
                await ctx.user.add_roles(role)
            d_membre[author]["pièces"] += pièce
            save("membre", d_membre)
            spam.remove(author)

@bot.tree.command(name="act_loto", description="lance des parties de loto")
async def Act_Loto(ctx, acti:int=1):
    global act
    symbole = "🍕🍔🍟🌭🥓🧇🥞🧈🍞🥐🥨🥯🌯🌮🥪🥙🧀🥖🍖🍗🥩🍠🥟🥠🍤🍣🦪🍛🍚🍙🍘🍥🍰🎂🍪🍩🍧🍦🥝🍈🍉🍊🍋🍌🍍🥭🍎🌽🍆🍅🍓🍒🍑🍐🍏🌶🍄🥑🥒🥬🥦🥔🧄"
    author = "magic"
    channel = bot.get_channel(1247815388037779536)
    act = bool(int(acti))
    nbr = 0
    if act:
        await ctx.response.send_message("test activer")
        for cle in d_temps.keys():
            d_temps[cle][-1] = time()
    else:
        await ctx.response.send_message("test désactiver")
    while act:
        if author in spam:
            await asyncio.sleep(2)
        else:
            nbr += 1
            spam.append(author)
            L = []
            text = ""
            for i in range(4):
                L.append(symbole[randint(0,len(symbole)-1)])
                if len(L)>1:
                    msg = await msg.edit(content=msg.content+L[-1])
                else:
                    msg = await channel.send(L[-1])
            pièce = 0
            while L != []:
                sym = L[0]
                n = L.count(sym)
                if n != 1:
                    val = 5*10**(n-2)
                    pièce += val
                    d_temps[val][-1] = time()-d_temps[val][-1]
                    print(val, d_temps[val][-1])
                    d_temps[val].append(time())
                    save("temps", d_temps)
                for i in range(n):
                    L.remove(sym)
            if pièce == 0:
                pièce -= 1
                await msg.edit(content=msg.content+f"\n**vous avez perdu {abs(pièce)} :coin: **\n")
            else:
                await msg.edit(content=msg.content+f"\n**vous avez gagné {pièce} :coin: **\n")
            if n == 4:
                await msg.edit(content=msg.content+f"\n**bingo !!! 🎉✨✨🎉**\n")
            d_membre[author]["pièces"] += pièce
            save("membre", d_membre)
            spam.remove(author)
    print(f"nombre de lancer : {nbr}")

@bot.tree.command(name="dé", description='lance des dés de types choisi (5d4+5d3*2d3 donne le résutat du calcul)')
async def Dé(ctx, d_dé:int):
    try:
        d_de = list(d_dé)
        for n in range(d_de.count(" ")):
            d_de.remove(" ")
        de = "".join(d_de)

        res = ""
        num = [""]
        for l in d_de:
            for t in l:
                if 48<=ord(t)<=57:
                    num[-1] += t
                else:
                    if len(num)==2:
                        cal = 0
                        for n in range(int(num[0])):
                            cal += randint(1,int(num[1]))
                        res += str(cal)
                        num = [""]
                    if t=="d":
                        num.append("")
                    else:
                        res += t

        if len(num)==2:
            cal = 0
            for n in range(int(num[0])):
                cal += randint(1,int(num[1]))
            res += str(cal)
        await ctx.response.send_message(f"pour {de} : vous avez obtenu {eval(res)}")
    except SyntaxError:
        await ctx.response.send_message(f"erreur dans la saisi de la commande")

@bot.tree.command(name="rôle", description="permet d'accéder à un des salons rôle")
async def Rôle(ctx):
    membre = ctx.user.name
    chan_cap = bot.get_channel(1249056027245281361)
    chan_uto = bot.get_channel(1249266886307221597)
    chan_com = bot.get_channel(1249055845459689513)

    if "pièces" in d_membre[membre].keys():
        channel_see = [chan_cap]
        channel_hide = [chan_uto,chan_com]
        if "patates" in d_membre[membre].keys():
            if d_membre[membre]["patates"]>d_membre[membre]["pièces"]:
                channel_see = [chan_com]
                channel_hide = [chan_cap,chan_uto]
            elif d_membre[membre]["patates"]==d_membre[membre]["pièces"]:
                channel_see = [chan_uto]
                channel_hide = [chan_cap,chan_com]
        for chan in channel_hide:
            await chan.set_permissions(ctx.user, view_channel=False)
        for chan in channel_see:
            await chan.set_permissions(ctx.user, view_channel=True)
    await ctx.response.send_message(f"{membre} permission de salon actualiser")

@bot.tree.command(name="dodo", description="éteint le bot")
async def Dodo(ctx):
    back_up()
    await ctx.response.send_message("le bot est éteint")
    await bot.close()

spam = []
bot.run(TOKEN)