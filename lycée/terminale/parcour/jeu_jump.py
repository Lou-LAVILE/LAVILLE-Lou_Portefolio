from dataclasses import dataclass
from pickle import *
from random import *
from math import*
from time import*
import pygame
import pytmx
import pyscroll

def checkFileExistance(filePath): # prend filePath ( str ) un chemin vers un fichier et test si ce fichier existe
    try:
        with open(filePath, "r") as f:
            return True
    except FileNotFoundError as e:
        return False
    except IOError as e:
        return False

class Music(): # gère la musique
    def __init__(self):
        pygame.mixer.init()
        self.music = pygame.mixer.music.load("music/space.ogg")
        pygame.mixer.music.play(-1, 0.0)
        self.song = {}
        for name,varia in [["jump",1],["mort",2],["save",2],["fall",5],["walk",1],["distortion",4]]:
            self.song[name] = []
            for n in range(varia):
                self.song[name].append(pygame.mixer.Sound(f'music/{name}/{n}.wav'))

    def play_song(self, name): # prend comme parmètre name ( str ) et joue le fichier son lier à name
        rand = randint(0,len(self.song[name])-1)
        self.song[name][rand].play()

    def stop_song(self, name): # prend comme parmètre name ( str ) et stop les fichiersS son lier à name
        for i in range(len(self.song[name])):
            self.song[name][i].stop()

class Interface(): # gère une interface avec les infos du chronomètre et du nombre de mort )
    def __init__(self, screen, element): #prend comme paramètre screen ( dimension de la fenêtre ) et element contenant la class Chrono et la class Conteur_mort
        self.screen = screen
        self.rect_screen = self.screen.get_rect()
        self.element = element

    def draw(self): # affiche les diffèrents élément de l'interface
        pygame.draw.rect(self.screen, (255, 255, 255), pygame.Rect(0, 0, self.rect_screen.width, 35))
        self.screen.blit(self.element[0].image, [5, 0])
        self.screen.blit(self.element[1].image, [self.rect_screen.width-self.element[1].rect.width-5, 0])

    def update(self): # actualise les diffèrents élément de l'interface
        for l in self.element:
            l.update()

class Chrono(): # gère le chronomètre
    def __init__(self, time): # prend comme paramètre un temps de départ
        self.time = time
        self.image = self.get_chrono()

    def get_time(self): # retourne le temps écouler entre le début et maintenant
        return int(time() - self.time)

    def get_chrono(self): # retourne un image du temps écouler entre le début et maintenant
        clock = gmtime(self.get_time())
        clock = strftime("%X", clock)
        font = pygame.font.SysFont('', 50)
        image = font.render(clock, True, (0, 0, 0), (255, 255, 255))
        return image

    def update(self): # actualise l'image du chronomètre
        self.image = self.get_chrono()

class Conteur_mort(): # gère le conteur de mort
    def __init__(self):
        self.compteur = 0
        self.image = self.get_mort()
        self.rect = self.image.get_rect()

    def get_mort(self): # retourne un image du nombre de mort depuis le début
        font = pygame.font.SysFont('', 50)
        image = font.render("mort : "+str(self.compteur), True, (0, 0, 0), (255, 255, 255))
        return image

    def update(self): # actualise l'image du nombre de mort
        self.image = self.get_mort()
        self.rect = self.image.get_rect()

class Player(pygame.sprite.Sprite): # gère le joueur
    def __init__(self, x, y, pseudo): # prend comme paramètre x et y les coordonées de base
        super().__init__()
        self.pseudo = pseudo
        self.costume_name = 1
        self.angle = 0
        self.grav = False
        self.position = [x, y]
        self.jump = True
        self.anime = [ 0, 0, 0 ]
        self.speed = [0, 0, 0, 0]
        self.speed_lim = [6, 5, 3, 3]
        self.change_animation()
        self.feet = pygame.Rect( 0, 0, self.image_rect.width * 0.5, self.image_rect.height*0.25)
        self.save = self.save_init()
        self.save_parcour = self.save_init()

    def save_init(self): # initialise la sauvegarde de données
        d = {}
        for cle in ['costume_name','angle','anime','position']:
            d[cle] = self.__dict__[cle]
        return [[d,0]]

    def save_data(self, type_save): # sauvegarde les données
        d = {}
        for cle, valeur in self.__dict__.items():
            if cle in self.__dict__[type_save][-1][0].keys():
                if type(valeur) == list:
                    valeur = valeur.copy()
                d[cle] = valeur
        if self.__dict__[type_save][-1][0].values() == d.values():
            self.__dict__[type_save][-1][1] += 1
        else:
            self.__dict__[type_save].append([d,0])

    def change_vitesse(self, L): # prend comme paramètre L une liste et change la vitesse dans les quatres points cardianaux selon les données de L
        for i in range (len(self.speed)):
            vit = self.speed[i]+L[i]
            if 0 <= vit :
                if vit <= self.speed_lim[i]:
                    self.speed[i] = vit
            else:
                self.speed[i] = 0

    def jump_on(self): # réinitilise la vitesse de saut et de chute et active le saut
        for i in range(2):
            self.speed[i] = 0
        self.jump = True

    def move(self): # gère les mouvement du personnage
        if self.jump:
            chute = -0.20
        else:
            chute = 0.20

        self.change_vitesse( [-0.1, chute, -0.15, -0.15] )

        if self.angle == 180:
            self.position[1] -= -self.speed[0] + self.speed[1]
            self.position[0] += -self.speed[2] + self.speed[3]
        elif self.angle == 0:
            self.position[1] += -self.speed[0] + self.speed[1]
            self.position[0] += -self.speed[2] + self.speed[3]
        elif self.angle == 90:
            self.position[0] += -self.speed[0] + self.speed[1]
            self.position[1] -= -self.speed[2] + self.speed[3]
        elif self.angle == -90:
            self.position[0] -= -self.speed[0] + self.speed[1]
            self.position[1] += -self.speed[2] + self.speed[3]

        if self.grav:
            axe = int(self.angle%180/90)
            self.position[axe] += (-int(self.position[axe]%16)+8)/10


    def move_right(self): self.change_vitesse( [0, 0, 0, 0.4] ) # ajuste la vitesse vers la droite
    def move_left(self): self.change_vitesse( [0, 0, 0.4, 0] ) # ajuste la vitesse vers la gauche
    def move_up(self): self.change_vitesse( [6, 0, 0, 0] ) # ajuste la vitesse vers le haut
    def move_down(self): self.change_vitesse( [0, 2, 0, 0] ) # ajuste la vitesse vers le bas

    def repo_anime(self): # réctifie l'animation pour la remettre en phase de repos
        if self.anime[2] > 0:
            self.anime[2] -= 0.1
        else:
            self.anime[0] = 1
        self.change_animation()

    def move_anime(self, vit): # change les images pour créé un animations de mouvement
        self.anime[2] = 1
        if self.anime[0] + vit >= 3:
            self.anime[0] = 0
        else:
            self.anime[0] += vit
        self.change_animation()

    def change_animation(self): # change l'image afficher selon la phase de l'animation et la direction du personnage
        self.sprite_sheet = pygame.image.load(f"player/player_{self.costume_name}.png")
        self.image_rect = self.sprite_sheet.get_rect()
        self.image_rect.width = self.image_rect.width/3
        self.image_rect.height = self.image_rect.height/4
        self.image = self.get_image(floor(self.anime[0])*self.image_rect.width, floor(self.anime[1])*self.image_rect.height)
        self.image.set_colorkey((0, 0, 0))
        self.image = pygame.transform.rotate(self.image, self.angle)

    def update(self): # actualise la zone de collision du personnage
        self.rect = self.image.get_rect()

        if self.angle == 180:
            self.rect.midtop = self.position
            self.feet = pygame.Rect( 0, 0, self.image_rect.width * 0.5, self.image_rect.height * 0.25)
            self.feet.midtop = self.rect.midtop
        elif self.angle == 0:
            self.rect.midbottom = self.position
            self.feet = pygame.Rect( 0,  0, self.image_rect.width * 0.5, self.image_rect.height * 0.25)
            self.feet.midbottom = self.rect.midbottom
        elif self.angle == 90:
            self.rect.midright = self.position
            self.feet = pygame.Rect( 0, 0, self.image_rect.height * 0.25, self.image_rect.width * 0.5)
            self.feet.midright = self.rect.midright
        elif self.angle == -90:
            self.rect.midleft = self.position
            self.feet = pygame.Rect( 0, 0, self.image_rect.height * 0.25, self.image_rect.width * 0.5)
            self.feet.midleft = self.rect.midleft

    def move_back(self): # échange la position actuel avec l'ancienne position
        self.position = self.save[-1][0]['position'].copy()
        self.update()

    def get_image(self, x, y): # retourne un rectangle d'image à partir de l'image des animations du personnage
        image_pseudo = self.get_pseudo()
        rect_pseudo = image_pseudo.get_rect()
        height = rect_pseudo.height+self.image_rect.height
        if self.image_rect.width > rect_pseudo.width:
            width = self.image_rect.width
        else:
            width = rect_pseudo.width
        canvas = pygame.Surface([width,height])
        canvas.blit(image_pseudo, ( (width-rect_pseudo.width)/2, 0), (0, 0, rect_pseudo.width, rect_pseudo.height) )
        canvas.blit(self.sprite_sheet, ( (width-self.image_rect.width)/2, rect_pseudo.height), (x, y, self.image_rect.width, self.image_rect.height) )
        return canvas

    def get_pseudo(self):
        font = pygame.font.SysFont('', 16)
        image = font.render(self.pseudo, True, (255, 255, 255))
        return image

class Clone(pygame.sprite.Sprite): # gère le clone
    def __init__(self, save, fact):
        self.save = save
        self.fact = fact
        self._Sprite__g = {}
        self.set_atribut()

    def set_atribut(self): # met les premiers attribut sauvegarder ( file )
        save = self.save
        fact = self.fact
        _Sprite__g = self._Sprite__g
        self.__dict__ = self.save[0][0].copy()
        self.__dict__['save'] = save
        self.__dict__['fact'] = fact
        self.__dict__['_Sprite__g'] = _Sprite__g
        self.change_animation()

    def change_animation(self): # change l'image afficher selon la phase de l'animation et la direction du clone
        self.sprite_sheet = pygame.image.load(f"player/player_{self.costume_name}.png")
        self.image_rect = self.sprite_sheet.get_rect()
        self.image = self.get_image(floor(self.anime[0])*self.image_rect.width/3, floor(self.anime[1])*self.image_rect.height/4)
        self.image.set_colorkey((0, 0, 0))
        self.image = pygame.transform.rotate(self.image, self.angle)
        self.image.set_alpha(255*self.fact)
        self.rect = self.image.get_rect()
        axe = {180:"self.rect.midtop",0:"self.rect.midbottom",90:"self.rect.midright",-90:"self.rect.midleft"}
        exec( f"{axe[self.angle]} = {self.position}" )

    def get_image(self, x, y): # retourne un rectangle d'image à partir de l'image des animations du clone
        image = pygame.Surface([self.image_rect.width/3,self.image_rect.height/4])
        image.blit(self.sprite_sheet, (0, 0), (x, y, self.image_rect.width/3, self.image_rect.height/4))
        return image

    def update(self): # actualise la auvegarde des attributs ( défile )
        if len(self.save) > 1:
            if self.save[0][1] == 0:
                self.save = self.save[1:len(self.save)]
                self.set_atribut()
            else:
                self.save[0][1] -= 1

@dataclass
class Map: # class qui sauvegarde les données de la carte
    name: str
    platforms: list
    portails: list
    gravites: dict
    tenues: list
    walls: list
    ends: list
    wins: list
    tps: list
    group: pyscroll.PyscrollGroup
    tmx_data: pytmx.TiledMap

class Wind_Manager: # gère la fenêtre
    def __init__(self, screen, player, L_clone, music, interface): # prend comme paramètre screen ( dimension de la fenêtre ) ainsi que la class Player et la class interface
        self.maps = dict()
        self.screen = screen
        self.player = player
        self.music = music
        self.interface = interface
        self.L_clone = L_clone
        self.current_map = "world"
        self.portail = "PS"
        self.win = False
        self.register_map("world")
        self.teleport_player(self.portail)

    def check_collisions(self): # gère les diffèrentes collisions
        for sprite in [self.get_group().sprites()[0]]:
            if sprite.feet.collidelist(self.get_end()) > -1:
                if not(self.win):
                    self.death()

            for name,colis in self.get_portail():
                if sprite.feet.collidelist([colis]) > -1:
                    if self.portail != name:
                        self.set_clone()
                    self.portail = name

            angle = True
            for name,colis in self.get_gravite().items():
                if sprite.feet.collidelist(colis) > -1:
                    angle = False
                    self.player.grav = True
                    name = int(name)
                    if  name != self.player.angle:
                        self.music.play_song("distortion")
                        self.player.angle = name
                        axe = -int(self.player.angle%180/90)+1
                        self.player.position[axe] += ((self.player.angle/90-axe)*-axe)*5
            if angle:
                self.player.angle = 0
                self.player.grav = False

            for name,colis in self.get_tp():
                if sprite.feet.collidelist([colis]) > -1:
                    if self.portail != "P"+name:
                        self.set_clone()
                    self.portail = "P"+name

            for name,colis in self.get_tenue():
                if sprite.feet.collidelist([colis]) > -1:
                    self.player.costume_name = name

            if sprite.feet.collidelist(self.get_win()) > -1:
                self.win = True

            if sprite.feet.collidelist(self.get_platform()) > -1:
                if not(self.player.jump):
                    self.music.play_song("fall")
                self.player.jump_on()
            else:
                if not(self.win):
                    self.player.jump = False

            if sprite.feet.collidelist(self.get_wall()) > -1:
                sprite.move_back()
                self.player.jump_on()

    def death(self): # gère la mort du joueur
        self.music.play_song("mort")
        self.teleport_player(self.portail)
        self.interface.element[1].compteur += 1
        self.set_clone()

    def set_clone(self): # gère l'apparition d'un clone
        if len(self.get_group().sprites()) > len(self.L_clone) > 0:
            self.maps[self.current_map].group.remove(self.L_clone[-1])
        self.L_clone.append(Clone(self.player.save, 0.25))
        self.maps[self.current_map].group.add(self.L_clone)
        self.player.save = self.player.save_init()

    def teleport_player(self, name): # prend comme paramètre name ( str ) et téléporte le joueur à un objet de ce nom
        self.music.play_song("distortion")
        point = self.get_object(name)
        self.player.position[0] = point.x
        self.player.position[1] = point.y
        self.player.save_data('save')

    def register_map(self, name): # prend comme paramètre name ( str )
        # charger la carte de nom name
        tmx_data = pytmx.util_pygame.load_pygame(f"map/{name}.tmx")
        map_data = pyscroll.data.TiledMapData(tmx_data)
        map_layer = pyscroll.orthographic.BufferedRenderer(map_data, self.screen.get_size())
        map_layer.zoom = 2.5

        # liste des collisions
        platforms = []
        portails = []
        gravites = {}
        tenues = []
        walls = []
        ends = []
        wins = []
        tps = []

        for obj in tmx_data.objects:
            if obj.type == "platform":
                platforms.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
            if obj.type == "portail":
                portails.append([obj.name, pygame.Rect(obj.x, obj.y, obj.width, obj.height)])
            if obj.type == "gravite":
                if obj.name in gravites.keys():
                    gravites[obj.name].append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
                else:
                    gravites[obj.name] = [pygame.Rect(obj.x, obj.y, obj.width, obj.height)]
            if obj.type == "tenue":
                tenues.append([obj.name, pygame.Rect(obj.x, obj.y, obj.width, obj.height)])
            if obj.type == "wall":
                walls.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
            if obj.type == "end":
                ends.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
            if obj.type == "win":
                wins.append(pygame.Rect(obj.x, obj.y, obj.width, obj.height))
            if obj.type == "tp":
                tps.append([obj.name, pygame.Rect(obj.x, obj.y, obj.width, obj.height)])

        # créé le groupe calque
        group = pyscroll.PyscrollGroup(map_layer=map_layer, default_layer=6)
        group.add(self.player)
        for l in self.L_clone:
            group.add(l)

        # sauvegarde la carte map
        self.maps[name] = Map(name, platforms, portails, gravites, tenues, walls, ends, wins, tps, group, tmx_data)

    # récéparation des diffèrents éléments de la class Map
    def get_map(self): return self.maps[self.current_map]
    def get_group(self): return self.get_map().group
    def get_platform(self): return self.get_map().platforms
    def get_portail(self): return self.get_map().portails
    def get_gravite(self): return self.get_map().gravites
    def get_tenue(self): return self.get_map().tenues
    def get_wall(self): return self.get_map().walls
    def get_end(self): return self.get_map().ends
    def get_win(self): return self.get_map().wins
    def get_tp(self): return self.get_map().tps

    def get_object(self, name): return self.get_map().tmx_data.get_object_by_name(name) # prend comme paramètre name ( str ) et récupère les coordonées d'un objet de nom name

    def draw(self): # affiche les diffèrent éléments de la fenêtre
        groups = self.get_group()
        groups.draw(self.screen)
        groups.center(self.player.rect.center)
        self.interface.draw()

    def update(self): # actualise les diffèrent éléments de la fenêtre
        self.get_group().update()
        if not(self.win):
            self.time = self.interface.element[0].get_time()
            self.interface.update()
            self.player.save_data('save_parcour')
        if len(self.L_clone) > 0:
            if len(self.L_clone[-1].save) <= 1:
                self.maps[self.current_map].group.remove(self.L_clone[-1])
                self.L_clone.pop()
        self.check_collisions()

class Game: # gère le jeu
    def __init__(self, name):
        # création de la fenêtre
        self.name = name
        self.keys_block = {'K_SPACE':False,'K_s':False,'K_s':False}
        self.screen = pygame.display.set_mode((1000, 700))
        pygame.display.set_caption("parcour")

        #génére les diffèrents élément du jeu joueur
        self.player = Player(0, 0, self.name)
        file = f"save_game/{self.name}"
        if checkFileExistance(file):
            name = open(file,"rb")
            L_clone = [ Clone( load(name), 0.75) ]
            name.close()
        else:
            self.time = 0
            L_clone = []
        L_clone.append( Clone(self.player.save, 0.25) )
        self.music = Music()
        self.interface = Interface(self.screen, [Chrono(time()), Conteur_mort()] )
        self.wind_manager = Wind_Manager(self.screen, self.player, L_clone, self.music, self.interface)

    def key_a(self): # gère l'utilisation des touches
        pressed = pygame.key.get_pressed()

        if pressed[pygame.K_BACKSPACE]:
            game = Game(self.name)
            game.run()

        if pressed[pygame.K_SPACE]:
            if not(self.keys_block['K_SPACE']):
                self.keys_block['K_SPACE'] = True
                self.wind_manager.death()
        else:
            self.keys_block['K_SPACE'] = False

        if pressed[pygame.K_s]:
            if not(self.keys_block['K_s']):
                self.keys_block['K_s'] = True
                self.music.play_song("save")
                name = open (f"save_game/{self.name}","wb")
                dump(self.player.save_parcour, name)
                name.close()
        else:
            self.keys_block['K_s'] = False

        if pressed[pygame.K_UP]:
            if self.player.jump:
                self.player.move_up()
            self.player.anime[1] = 0
            self.player.move_anime(0.15)
        if pressed[pygame.K_DOWN]:
            self.player.move_down()
            self.player.anime[1] = 3
            self.player.move_anime(0.15)
        if self.player.angle == 180:
            if pressed[pygame.K_RIGHT]:
                self.player.move_left()
                self.player.anime[1] = 2
                self.player.move_anime(0.15)
            if pressed[pygame.K_LEFT]:
                self.player.move_right()
                self.player.anime[1] = 1
                self.player.move_anime(0.1)
        else:
            if pressed[pygame.K_LEFT]:
                self.player.move_left()
                self.player.anime[1] = 1
                self.player.move_anime(0.15)
            if pressed[pygame.K_RIGHT]:
                self.player.move_right()
                self.player.anime[1] = 2
                self.player.move_anime(0.1)
        if pressed[pygame.K_LEFT] or pressed[pygame.K_RIGHT]:
            if not(pygame.mixer.get_busy()):
                self.music.play_song("walk")
        else:
            self.music.stop_song("walk")

        self.player.repo_anime()

    def run(self): # boucle du jeu
        clock = pygame.time.Clock()

        running = True
        while running:
            self.player.save_data('save')
            self.key_a()
            self.player.move()
            self.wind_manager.update()
            self.wind_manager.draw()
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            clock.tick(60)
        pygame.quit()

pygame.init()
game = Game(input("Nom de joueur : "))
game.run()


