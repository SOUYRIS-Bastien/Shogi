'''
Projet de Souyris Bastien et Sabater Mathys
'''
from tkinter import *
from PIL import Image,ImageTk
from pygame import mixer
import sys
import os

def resource_path(relative_path):
    """Obtenir le chemin absolu vers la ressource, fonctionne pour le dev et pour PyInstaller"""
    try:
        # PyInstaller crée un dossier temporaire et stocke le chemin dans _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

#dictionnaire des couleurs avec leurs couleurs associées
themes = {
    "#C07E7E": "#2C3E50",
    "#2C3E50": "#C07E7E",
    "#F8E8A2": "#E8F4F8",
    "#E8F4F8": "#F8E8A2",
    "#41110F": "#ECF0F1",
    "#ECF0F1": "#41110F",
    "#F8AFAF": "#54708B",
    "#54708B": "#F8AFAF",
    "#F5E942": "#F39C12",
    "#F39C12": "#F5E942",
    "#F13838": "#E74C3C",
    "#E74C3C": "#F13838",
    "#B55410": "#032F55",
    "#032F55": "#B55410",
    "#823A08": "#23303D",
    "#23303D": "#823A08",
    "#000000": "#53626E",
    "#53626E": "#000000",
    "#FCC3C3": "#CDC4FF",
    "#CDC4FF": "#FCC3C3"}

#couleurs actuelles
coulFond = "#C07E7E"
coulPiece = "#F8E8A2"
coulTexte = "#41110F"
coulFondBouton = "#F8AFAF"
coulHighlight = "#F5E942"
coulActive = "#F13838"
coulPlateau = "#B55410"
coulCase = "#823A08"
coulBordure = "#000000"
coulFondCurseur = "#FCC3C3"

espX, espY = 18, 11 # unite arbitraire d'espacement

#initialisation fenetre
fenetre = Tk()
fenetre.title("Shogi")

largeur = fenetre.winfo_screenwidth()
hauteur = fenetre.winfo_screenheight()

fenetre.minsize(largeur, hauteur)
fenetre.state('zoomed')

# instance de pil pour rendre utilisable
jour_path = resource_path("medias/fonds/jour.jpg")
img = Image.open(jour_path)
img_resize = img.resize((largeur, hauteur), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(img_resize)

#initialisation canvas
fond = Canvas(fenetre, width=largeur, height=hauteur, highlightthickness=0, bg=coulFond)
fond.pack()
fond.focus_set()
fond.pack_propagate(False)#pour eviter le resize automatiqued par les enfants
fond.bg_photo = bg_photo # stokage pour eviter le garbagecolector

# case: taille de chaque case. stock: l'endroit ou on met les pions
CotePlateau = hauteur / 11 * 10
CoteCase = hauteur / espY
CoteStock = 3 * CoteCase

#idPions: chaque pion et son imgage on le même id/equipe: suivi de l'equipe au long de la partie
idPion = 0 
equipe = 'B'
langue = 'original'
theme = "jour"

#parametres boutons
sepBouton = hauteur / 10
longueurBouton = largeur//40
largeurBouton = hauteur//260

#factorisation
deltaX, deltaY = (largeur * (0.5 / espX), hauteur * (0.5 / espY))
deltamX, deltamY = (largeur * ((espX - 0.5) / espX), hauteur * ((espY - 0.5) / espY))

# retouver les coordonées a partir d'indices et vice versa
conversionPente = int(hauteur / espY)
conversionOriginePlateau = int(largeur / 2 - 0.45 * CotePlateau)

plateau = [[('l','A'),('c', 'A'),('a', 'A'),('o', 'A'),('r', 'A'),('o', 'A'),('a', 'A'),('c', 'A'),('l', 'A')],
          ['',('t', 'A'),'','','','','',('f','A'),''],
          [('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A')],
          ['','','','','','','','',''],
          ['','','','','','','','',''],
          ['','','','','','','','',''],
          [('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B')],
          ['',('f', 'B'),'','','','','',('t','B'),''],
          [('l','B'),('c', 'B'),('a', 'B'),('o', 'B'),('r', 'B'),('o', 'B'),('a', 'B'),('c', 'B'),('l', 'B')],]

#factorisation déplacement
deplMultiple = ((1,0),),((1,1),),((1,-1),),((0,-1),),((0,1),),((-1,0),)

#caractéristiques des pièces
caracPions = {'p' : ('medias/original/pion.png', (((1,0),),)),
              'l' : ('medias/original/lance.png', (((1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(8,0)),)),
              'f' : ('medias/original/fou.png', (((1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8)),((-1,1),(-2,2),(-3,3),(-4,4),(-5,5),(-6,6),(-7,7),(-8,8)),((-1,-1),(-2,-2),(-3,-3),(-4,-4),(-5,-5),(-6,-6),(-7,-7),(-8,-8)),((1,-1),(2,-2),(3,-3),(4,-4),(5,-5),(6,-6),(7,-7),(8,-8)))),
              't' : ('medias/original/tour.png', (((1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(8,0)),((-1,0),(-2,0),(-3,0),(-4,0),(-5,0),(-6,0),(-7,0),(-8,0)),((0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8)),((0,-1),(0,-2),(0,-3),(0,-4),(0,-5),(0,-6),(0,-7),(0,-8)))),
              'c' : ('medias/original/cavalier.png', (((2,-1),),((2,1),))),
              'a' : ('medias/original/generalargent.png', (((1,0),),((1,1),),((-1,-1),),((1,-1),),((-1,1),))),
              'o' : ('medias/original/generalor.png', (deplMultiple)),
              'r' : ('medias/original/roi.png', (((1,1),),((1,0),),((1,-1),),((0,1),),((0,-1),),((-1,1),),((-1,0),),((-1,-1),))),
              'pP' : ('medias/original/pionP.png', (deplMultiple)),
              'cP' : ('medias/original/cavalierP.png', (deplMultiple)),
              'fP' : ('medias/original/fouP.png', (((1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8)),((-1,1),(-2,2),(-3,3),(-4,4),(-5,5),(-6,6),(-7,7),(-8,8)),((-1,-1),(-2,-2),(-3,-3),(-4,-4),(-5,-5),(-6,-6),(-7,-7),(-8,-8)),((1,-1),(2,-2),(3,-3),(4,-4),(5,-5),(6,-6),(7,-7),(8,-8)), ((1,0),),((-1,0),),((0,1),),((0,-1),))),
              'aP' : ('medias/original/generalargentP.png', (deplMultiple)),
              'lP' : ('medias/original/lanceP.png', (deplMultiple)),
              'tP' : ('medias/original/tourP.png', (((1,0),(2,0),(3,0),(4,0),(5,0),(6,0),(7,0),(8,0)),((-1,0),(-2,0),(-3,0),(-4,0),(-5,0),(-6,0),(-7,0),(-8,0)),((0,1),(0,2),(0,3),(0,4),(0,5),(0,6),(0,7),(0,8)),((0,-1),(0,-2),(0,-3),(0,-4),(0,-5),(0,-6),(0,-7),(0,-8)), ((1,1),),((1,-1),),((-1,1),),((-1,-1),)))}

stockCasesA = []
stockCasesB = []

stock = [["p", "l", "f"],
          ["t", None, "a"],
          ["o", None, "c"],]

#listes utilisées 
listeJeu = []
listeAccueil = []
listeFin = []
listeParametres = []
listeMode = []
listePieces = []
listeTout = []
listeCases = []

#variables pour intéraction clics etc
pieceClique = None
imageClique = None
position = None
origine = None
dernierEcran = "accueil"

# Initialiser le module mixer pour la gestion du son
mixer.init()
# Charger et jouer la musique d'ambiance
mixer.music.load(resource_path('medias/musiques/jour.mp3'))
mixer.music.play(loops=-1)  # Joue en boucle infinie

sonDeplacement = mixer.Sound(resource_path('medias/musiques/depl.mp3'))
sonCapture = mixer.Sound(resource_path('medias/musiques/capture.mp3'))

class piece:    
    def __init__(self,x,y,equipe,nomPiece):
        self.x = x
        self.y = y
        self.enStock = False
        self.equipe = equipe
        self.piece = self.placer()
        self.nom  = nomPiece
        self.temp_image = ImageTk.PhotoImage(Image.open(resource_path(caracPions[nomPiece][0])).resize((int(CoteCase/2)-10, int(CoteCase/1.5)), Image.Resampling.LANCZOS))
        self.image = self.setImage()
        self.deplacements = caracPions[nomPiece][1]
        listePieces.append(self)
        
    def placer(self):
        d = CoteCase/10  #unité d'espacement
        x, y = self.x, self.y #simplification

        if self.equipe =='B':
            pion = fond.create_polygon(x+d,y+(d*9),x+(2*d), y+(3*d),x+(5*d),y+d,x+(8*d),y+(3*d),x+(9*d),y+(9*d), fill=coulPiece, tags=['piece',idPion], state="hidden", outline="black")
        else:
            pion = fond.create_polygon(x+d,y+d,x+(2*d), y+(7*d),x+(5*d),y+(9*d),x+(8*d),y+(7*d),x+(9*d),y+d, fill=coulPiece, tags=['piece',idPion], state="hidden", outline="black")
        return pion
    
    def setImage(self):
        global idPion
        
        img = fond.create_image(self.x + CoteCase/2, self.y + CoteCase/2, image=self.temp_image, tags=['image',idPion], state="hidden")
        idPion += 1
        fond.tag_raise(img)
        return img
        
    def getPosition(self):
        return (float(self.x), float(self.y))
    
    def replacer(self, x, y):
        dx = x - self.x
        dy = y - self.y
        self.deplacer(dx, dy)
        self.x = x
        self.y = y
    
    def deplacer(self, x, y):
        fond.move(self.piece, x, y)
        fond.move(self.image, x, y)
        fond.tag_raise(self.piece)
        fond.tag_raise(self.image)
        self.x += x
        self.y += y

    def memeEquipe(self, equipe):
        return self.equipe == equipe
    
    def highlight(self, indX, indY, listeCases):
        listeDepa = []
        for dep in self.deplacements:
                for coor in dep:
                    x, y = coor[0], coor[1]
                    if self.equipe == 'A':
                        nindY, nindX = indY + x, indX + y
                    else:
                        nindY, nindX = indY - x, indX - y   
                    if 0 <= nindY < 9 and 0 <= nindX < 9:
                        if isinstance(plateau[nindY][nindX], piece) and plateau[nindY][nindX].equipe == self.equipe:
                            break
                        listeDepa.append(listeCases[nindX][nindY])
                        if isinstance(plateau[nindY][nindX], piece) and plateau[nindY][nindX].equipe != self.equipe: 
                            break
                    else:
                        break
        return listeDepa
    
    def highlight2(self, listeCases):
        listeDep = []
        for dep in self.deplacements:
                for coor in dep:
                    x, y = coor[0], coor[1]
                    nindY, nindX = int((self.y - conversionPente) // conversionPente), int((self.x - conversionOriginePlateau) // conversionPente)
                    if self.equipe == 'A':
                        nindY, nindX = nindY + x, nindX + y
                    else:
                        nindY, nindX = nindY - x, nindX - y   
                    if 0 <= nindY < 9 and 0 <= nindX < 9:
                        if isinstance(plateau[nindY][nindX], piece) and plateau[nindY][nindX].equipe == self.equipe:
                            break
                        listeDep.append(listeCases[nindX][nindY])
                        if isinstance(plateau[nindY][nindX], piece) and plateau[nindY][nindX].equipe != self.equipe: 
                            break
                    else:
                        break
        return listeDep

    def highlightParachutage(self):
        global listeCases
        dep = []
        for x in range(9):
            for y in range(9):
                # Case occupée interdit
                if plateau[y][x] != '':
                    continue

                # Règles 
                if self.nom == 'p':  
                    # Interdit de parachuter un pion dans une colonne où on en a déjà un
                    if pionDansColonne(self.equipe, x):
                        continue
                    # Interdit de parachuter sur la dernière ligne
                    if (self.equipe == 'A' and y == 0) or (self.equipe == 'B' and y == 8):
                        continue

                if self.nom == 'c': 
                    if (self.equipe == 'A' and y <= 1) or (self.equipe == 'B' and y >= 7):
                        continue

                if self.nom == 'l':  
                    if (self.equipe == 'A' and y == 0) or (self.equipe == 'B' and y == 8):
                        continue
                
                #  surbrillance
                dep.append(listeCases[x][y])    
        return dep


    def setStock(self):
        self.enStock = True
        fond.itemconfig(self.image, tags=["image", "piece", "stock_piece"])
        fond.itemconfig(self.piece, tags=["piece", "stock_piece"])

    #factorisation
    def ajouter(self):
        listeJeu.append(self.piece)
        listeJeu.append(self.image)
    
    def supprimer(self):
        try:
            listeJeu.remove(self.piece)
            listeJeu.remove(self.image)
        except:
            pass
    def seDetruire(self):
        fond.delete(self.piece)
        fond.delete(self.image)
        self.supprimer()
        listePieces.remove(self)





# ---- divers fonctions utilitaires ---- #
def promotion(event):
    global indX, indY, equipe
    indX, indY = coordsToIndices(event.x, event.y)
    if 0 <= indX < 9 and 0 <= indY < 9:
        if isinstance(plateau[indY][indX], piece):
            pieceN = plateau[indY][indX]
            if (pieceN.equipe == 'B' == equipe and indY <= 2 and equipe == 'B') or (pieceN.equipe == 'A' == equipe and indY >= 6):
                if pieceN.nom + 'P' in caracPions:
                    x, y = indicesToCoords(indX, indY)

                    plateau[indY][indX] = piece(x ,y , pieceN.equipe, pieceN.nom + 'P')
                    pieceN.destroy()
                    nouvellePiece(plateau[indY][indX])
                    
                    pieceN = None
                    equipe = changerEquipe(equipe)

def stockerPiece(Piece:piece):
    pieceCree = None
    for i in range(3):
        for j in range(3):
            if stock[j][i] == Piece.nom[0]:
                nom = Piece.nom
                if Piece.equipe == 'A':
                    x, y = stockCasesB[i][j][0],stockCasesB[i][j][1]
                    tempEquipe = 'B'
                else: 
                    x, y = stockCasesA[i][j][0],stockCasesA[i][j][1]
                    tempEquipe = 'A'
                pieceCree = piece(x, y, tempEquipe, nom)
                nouvellePiece(pieceCree)
                pieceCree.setStock()

def pionDansColonne(equipe, col):
    for y in range(9):
        p = plateau[y][col]
        # Accept both tuple (initial) and piece (after placement)
        if isinstance(p, piece):
            if p.nom == 'p' and p.equipe == equipe:
                return True
        elif isinstance(p, tuple):
            if p[0] == 'p' and p[1] == equipe:
                return True
    return False 





# ---- factorisation ---- #
def nouvellePiece(piece):
    global listeJeu
    fond.itemconfig(piece.image, state='normal')
    fond.itemconfig(piece.piece, state='normal')
    piece.ajouter()

def surligner(deps):
    global coulHighlight
    for dep in deps:
        fond.itemconfig(dep, fill=coulHighlight)

def desurligner(deps):
    global coulCase
    for dep in deps:
        fond.itemconfig(dep, fill=coulCase)

def capturerPiece(pieceProchaine, indXr, indYr):
    pieceProchaine.nom = pieceProchaine.nom[0]
    stockerPiece(pieceProchaine)
    fond.delete(pieceProchaine.piece)
    fond.delete(pieceProchaine.image)
    listePieces.remove(pieceProchaine)
    plateau[indYr][indXr] = ''

def coordsToIndices(x, y):
    indX = int((x - conversionOriginePlateau) // conversionPente)
    indY = int((y - conversionPente) // conversionPente)
    return [indX, indY]

def indicesToCoords(indX, indY):
    x = indX * conversionPente + conversionOriginePlateau
    y = indY * conversionPente + conversionPente
    return [x, y]

def changerEquipe(equipe):
    if equipe == 'B':
        equipe = 'A'
    else:
        equipe = 'B'
    return equipe

def clearListePieces():
    for p in listePieces:
        p.seDetruire()





# ---- fonctions de changements utilisateurs ---- #
def changerLangue():
    global caracPions, langue
    if langue == 'original':
        langue = 'traduit'
        listeParametres[2].configure(text="LANGUE : traduit")
        for key in caracPions:
            caracPions[key] = (caracPions[key][0].replace('original', langue), caracPions[key][1])
    else:
        langue = 'original'
        listeParametres[2].configure(text="LANGUE : original")
        for key in caracPions:
            caracPions[key] = (caracPions[key][0].replace('traduit', langue), caracPions[key][1])
    
    for piece in listePieces:
        fond.delete(piece.image)
        piece.temp_image = ImageTk.PhotoImage(Image.open(resource_path(caracPions[piece.nom][0])).resize((int(CoteCase/2)-10, int(CoteCase/1.5)), Image.Resampling.LANCZOS))
        piece.image = piece.setImage()
        listeJeu.append(piece.image)
        fond.tag_raise(piece.image)

def changerVolume(vol):
    mixer.music.set_volume(float(vol) / 100)

def changerTheme():
    global theme
    if theme == "jour":
        theme = "nuit"
    else:
        theme = "jour"

    listeParametres[3].configure(text="THEME : " + theme)   

    global themes, listeTout
    listeTout = listeTout[:2] + listeAccueil + listeParametres + listeJeu + listeFin + listeMode
    for item in listeTout:
        try:
            fond.itemconfig(item, fill=themes[fond.itemcget(item, 'fill')])
            fond.itemconfig(item, outline=themes[fond.itemcget(item, 'outline')])
        except:
            try:
                item.config(bg=themes[item.cget('bg')], )
                item.config(fg=themes[item.cget('fg')])
                item.config(activebackground=themes[item.cget('activebackground')])
                item.config(activeforeground=themes[item.cget('activeforeground')])
            except:
                try:
                    item.config(troughcolor=themes[item.cget('troughcolor')])
                except:
                    pass
    
    img = Image.open(resource_path("medias/fonds/" + theme + ".jpg"))
    img_resize = img.resize((largeur, hauteur), Image.LANCZOS)
    bg_photo = ImageTk.PhotoImage(img_resize)
    # Mettre à jour l'image du jeu et garder une référence
    fond.itemconfig(listeJeu[0], image=bg_photo)
    fond.bg_photo = bg_photo
    fond.update_idletasks()

    musicPath = resource_path(f'medias/musiques/{theme}.mp3')
    mixer.music.stop()
    mixer.music.load(musicPath)
    mixer.music.play(loops=-1)

    global coulFond, coulHighlight, coulPiece, coulCase, coulTexte, coulFondBouton, coulActive, coulPlateau, coulBordure
    coulFond = themes[coulFond]
    coulHighlight = themes[coulHighlight]
    coulPiece = themes[coulPiece]
    coulCase = themes[coulCase]
    coulTexte = themes[coulTexte]
    coulFondBouton = themes[coulFondBouton]
    coulActive = themes[coulActive]
    coulPlateau = themes[coulPlateau]
    coulBordure = themes[coulBordure]
    fond.configure(bg=coulFond)

