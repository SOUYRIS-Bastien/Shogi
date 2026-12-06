'''
Projet de Souyris Bastien et Sabater Mathys
'''
from Shogi_Modele import *
from random import choice
import Shogi_Modele
from time import sleep

# ---- regroupement des fonctions de création ---- #
def creerJeuEntier():
    global listeJeu, listeAccueil, listeFin

    # création et stockage de l'accueil
    creerAccueil()

    #création et stockage de la fin
    creerFin()

    # création et stockage du jeu
    creerJeu()
    
    # création et stockage des paramètres
    creerParametres()

    # création des menus
    creerMode()



# ---- création de toutes les fenêtres---- #
def creerAccueil():
    listeAccueil.append(fond.create_text(largeur/2, hauteur/8, text="Shogi", font=("Arial", 100), fill=coulTexte, tags="accueil",state="hidden"))
    listeAccueil.append(creerBouton("JOUER", afficherMode))
    listeAccueil.append(creerBouton("PARAMETRES", afficherParametres))
    listeAccueil.append(creerBouton("QUITTER", fenetre.quit))

def creerParametres():
    listeParametres.append(fond.create_text(largeur/2, hauteur/8, text="Paramètres", font=("Arial", 100), fill=coulTexte, tags="accueil",state="hidden"))
    listeParametres.append(creerBouton("RETOUR", afficherAccueil))
    listeParametres.append(creerBouton("LANGUE : original", changerLangue))
    # centrer label et scalea
    frameVolume = Frame(fond, bg=coulFond, bd=0, highlightthickness=0)
    labelVolume = Label(frameVolume, text="Volume musique", font=("Arial", int(hauteur/80)), bg=coulFond, fg=coulTexte)
    labelVolume.pack(side="top", pady=(0, 5))
    curseurVolume = Scale(frameVolume, from_=0, to=100, orient=HORIZONTAL, 
                            command=changerVolume,
                            font=("Arial", int(hauteur/80)), 
                            bg=coulFond, 
                            fg=coulTexte,
                            bd=0,
                            highlightthickness=0,
                            cursor="hand2",
                            length=longueurBouton*9.2,
                            troughcolor=coulFondCurseur)
    curseurVolume.set(50)
    curseurVolume.pack(side="top")
    listeParametres.append(creerBouton("theme : jour", changerTheme))
    listeParametres.append(frameVolume)
    listeTout.append(labelVolume)
    listeTout.append(curseurVolume)
    listeTout.append(frameVolume)

def creerJeu():
    listeJeu.append(fond.create_image(0, 0, anchor=NW, image=Shogi_Modele.bg_photo, state="hidden"))
    #placement du plateau
    listeJeu.append(fond.create_rectangle(largeur / 2 - 0.5 * CotePlateau, deltaY, largeur / 2 + 0.5 * CotePlateau, deltamY, fill=Shogi_Modele.coulPlateau, outline='', state="hidden"))      
                 
    #placement des cases stock 
    for i in range(3):
        stockCasesA.append([])
        stockCasesB.append([])
        for j in range(3):
            
            if j == 1 or j == 2:
                if i == 1:
                    continue
            caseStockA = fond.create_rectangle(deltaX + i * CoteCase, deltaY + j * CoteCase, deltaX + (i + 1) * CoteCase, deltaY + (j + 1) * CoteCase, fill=Shogi_Modele.coulCase, outline=Shogi_Modele.coulBordure, state="hidden")
            caseStockB = fond.create_rectangle(deltamX - (2 - i) * CoteCase, deltamY - (2 - j) * CoteCase, deltamX - (2 - i + 1) * CoteCase, deltamY - (2 - j + 1) * CoteCase, fill=Shogi_Modele.coulCase, outline=Shogi_Modele.coulBordure, state="hidden")
            stockCasesA[i].append((int(deltaX + i * CoteCase), int(deltaY + j * CoteCase)))
            stockCasesB[i].append((int(deltamX - (2 - i + 1) * CoteCase), int(deltamY - (2 - j + 1) * CoteCase)))
            listeJeu.append(caseStockA)
            listeJeu.append(caseStockB)
    #placement des cases du plateau et création des pièces
    for i in range(9):
        listeCases.append([])
        for j in range(9):
            x0r, y0r, x1r, y1r = (largeur / 2 - 0.45 * CotePlateau + i * CoteCase, hauteur / espY + j * CoteCase, largeur / 2 - 0.45 * CotePlateau + (i + 1) * CoteCase, hauteur / espY + (j + 1) * CoteCase)
            case = fond.create_rectangle(x0r, y0r, x1r, y1r, fill=Shogi_Modele.coulCase, outline=Shogi_Modele.coulBordure, tags=['case', "jeu"], state="hidden")
            listeCases[i].append(case)
            listeJeu.append(case)
            if Shogi_Modele.plateau[j][i] != '':
                Shogi_Modele.plateau[j][i] = piece( x0r,y0r, Shogi_Modele.plateau[j][i][1], Shogi_Modele.plateau[j][i][0])
                Shogi_Modele.plateau[j][i].ajouter()
    
    #raise tte les images sinon elles se voient pas
    fond.tag_raise('image')

def creerFin():
    listeFin.append(fond.create_text(largeur/2, hauteur/6, text="", font=("Arial", 50), fill=coulTexte, tags="fin", state="hidden"))
    listeFin.append(creerBouton("REJOUER", afficherMode))
    listeFin.append(creerBouton("ACCUEIL", afficherAccueil))
    
def creerMode():
    listeMode.append(fond.create_text(largeur/2, hauteur/8, text="Choisissez le mode", font=("Arial", 60), fill=coulTexte, tags="menu_mode", state="hidden"))
    listeMode.append(creerBouton("BOT FACILE", lambda: demarrerJeuBot('easy')))
    listeMode.append(creerBouton("MULTIJOUEUR LOCAL", lambda: demarrerJeuBot(None)))
    listeMode.append(creerBouton("RETOUR", afficherAccueil))
    




# ---- fonctions d'affichage des fenêtres ---- #
def afficherAccueil():
    global dernierEcran
    dernierEcran = "accueil"    
    # fenetres d'ou on peut arriver
    modifierVue(listeFin, "hidden")
    modifierVue(listeParametres, "hidden")
    modifierVue(listeMode, "hidden")

    # affichage de l'accueil
    modifierVue(listeAccueil, "normal")

def afficherParametres(event=None):
    # fenetres d'ou on peut arriver
    global dernierEcran
    if dernierEcran == "accueil":
        modifierVue(listeAccueil, "hidden")
        listeParametres[1].configure(command=afficherAccueil)
    else:
        modifierVue(listeJeu, "hidden")
        listeParametres[1].configure(command=afficherJeu)
        fond.unbind('<ButtonPress-1>')
        fond.unbind("<Escape>")
        fond.tag_unbind("stock_piece", "<ButtonPress-1>")

    # affichage des paramètres
    modifierVue(listeParametres, "normal")

def afficherJeu():
    global dernierEcran
    dernierEcran = "jeu"
    # fenetres d'ou on peut arriver         
    modifierVue(listeMode, "hidden")
    modifierVue(listeFin, "hidden")
    modifierVue(listeParametres, "hidden")

    # affichage du jeu
    modifierVue(listeJeu, "normal")


    # ---- assignements pour les évênements ---- #
    fond.bind("<B1-Motion>", glisserSouris)
    fond.bind("<ButtonRelease-1>", relacherSouris)
    fond.bind("<ButtonPress-3>", promotion)
    fond.tag_bind("stock_piece", "<ButtonPress-1>", cliqueStock)
    fond.bind('<Escape>', afficherParametres)
    fond.bind("<ButtonPress-1>", cliqueSouris)
    
    
def afficherFin():
    # fenetres d'ou on peut arriver
    modifierVue(listeJeu, "hidden")

    # affichage de la fin
    modifierVue(listeFin, "normal")

def afficherMode():
    # fenetres d'ou on peut arriver
    modifierVue(listeAccueil, "hidden")
    modifierVue(listeFin, "hidden")


    # affichage du menu de choix du mode
    modifierVue(listeMode, "normal")
    




# ---- évênements de jeu ---- #
def cliqueSouris(event):
    global pieceClique, imageClique, position, listeDep, indX, indY, origine, pieceN
    indX, indY = coordsToIndices(event.x, event.y)

    if 0 <= indX < 9 and 0 <= indY < 9:
        pieceN = Shogi_Modele.plateau[indY][indX]
        position = (event.x, event.y) 
        if isinstance(pieceN, piece) and pieceN.memeEquipe(equipe):
            origine = pieceN.getPosition()  
            listeDep = pieceN.highlight(indX, indY, listeCases)
            if listeDep:
                pieceClique = pieceN.piece
                imageClique = pieceN.image            
                surligner(listeDep)
                sonDeplacement.play()
                
def glisserSouris(event):
    global pieceClique
    if pieceClique == None:
        return
    
    global imageClique, position, pieceN, listeDep
    if listeDep != []:
        dx = event.x - position[0]
        dy = event.y - position[1]
        pieceN.deplacer(dx, dy)

        position = (event.x, event.y)

def relacherSouris(event):
    global pieceClique, pieceN, position, origine, listeDep, equipe, imageClique, listeCoups

    if not pieceClique:
        return

    indXr, indYr = coordsToIndices(event.x, event.y)
    if 0 <= indXr < 9 and 0 <= indYr < 9 and listeCases[indXr][indYr] in listeDep:
        if pieceN.enStock:
            # Case libre garantie par highlight_parachutage
            Shogi_Modele.plateau[indYr][indXr] = pieceN
            pieceN.enStock = False
            x, y = indicesToCoords(indXr, indYr)
            pieceN.replacer(x, y)
            fond.itemconfig(pieceN.image, tags=["image", "piece"])
            fond.itemconfig(pieceN.piece, tags=["piece"])
            equipe = changerEquipe(equipe)
            
            if botDifficulte == 'easy' and equipe == 'A':
                
                jouerFacile()
        else:
            relacher(indX, indY, indXr, indYr)
            sonCapture.play()
        
    else:
        pieceN.replacer(origine[0], origine[1])
        sonDeplacement.play()

    desurligner(listeDep)
    origine = None
    listeDep = []
    pieceClique = None
    imageClique = None
    position = None


def cliqueStock(event):
    global pieceClique, pieceN, position, origine, listeDep

    # Trouver l’item cliqué
    items = fond.find_overlapping(event.x, event.y, event.x, event.y)

    for p in listePieces:
        if (p.piece in items or p.image in items) and p.equipe == equipe:

            pieceN = p
            pieceClique = p.piece
            position = (event.x, event.y)
            origine = p.getPosition()

            # Surbrillance des cases où le parachutage est autorisé
            listeDep = pieceN.highlightParachutage()
            surligner(listeDep)
            sonDeplacement.play()
            return
        


    


# ---- BOT ---- #
def demarrerJeuBot(difficulte):
    global botDifficulte, equipe
    botDifficulte = difficulte
    equipe = 'B'
    modifierVue(listeMode, "hidden")
    afficherJeu()

def jouerFacile():
    global equipe, listePieces
    piecesBot = []
    for p in listePieces:
        if p.equipe == 'A' and not p.enStock and p.highlight2(listeCases) != []:
            piecesBot.append((p, p.x, p.y))
    pieceSel = choice(piecesBot)
    x, y = coordsToIndices(pieceSel[1], pieceSel[2])
    deps = pieceSel[0].highlight2(listeCases)
    caseSel = choice(deps)
    tx, ty = coordsToIndices(fond.coords(caseSel)[0], fond.coords(caseSel)[1])
    pieceProchaine = Shogi_Modele.plateau[ty][tx]
    if pieceProchaine != '' and not pieceSel[0].memeEquipe(pieceProchaine.equipe):
        if pieceProchaine.nom == 'r':
            finDep()
            return
        else:
            pieceProchaine.nom = pieceProchaine.nom[0]
            stockerPiece(pieceProchaine)
            pieceProchaine.seDetruire()
            Shogi_Modele.plateau[ty][tx] = ''
    
    Shogi_Modele.plateau[ty][tx], Shogi_Modele.plateau[y][x] = Shogi_Modele.plateau[y][x], Shogi_Modele.plateau[ty][tx]
    pieceSel[0].replacer(conversionOriginePlateau + tx * conversionPente, conversionPente + ty * conversionPente)
    sleep(0.5)

    equipe = changerEquipe(equipe)
    return





# ---- factorisations pour lisibilité/praticité ---- #
def finDep():
    global equipe
    modifierVue(listeJeu, "hidden")

    clearListePieces()
    listeJeu.clear()
    listeCases.clear()
    stockCasesA.clear()
    stockCasesB.clear()

    fond.itemconfig(listeFin[0], text="Victoire au joueur " + equipe)
    equipe = 'B'
    
    Shogi_Modele.plateau = [[('l','A'),('c', 'A'),('a', 'A'),('o', 'A'),('r', 'A'),('o', 'A'),('a', 'A'),('c', 'A'),('l', 'A')],
                    ['',('t', 'A'),'','','','','',('f','A'),''],
                    [('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A'),('p','A')],
                    ['','','','','','','','',''],
                    ['','','','','','','','',''],
                    ['','','','','','','','',''],
                    [('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B'),('p','B')],
                    ['',('f', 'B'),'','','','','',('t','B'),''],
                    [('l','B'),('c', 'B'),('a', 'B'),('o', 'B'),('r', 'B'),('o', 'B'),('a', 'B'),('c', 'B'),('l', 'B')]]
    creerJeu()
    changerTheme()
    changerTheme()
    afficherFin()
    return

def relacher(indX, indY, indXr, indYr):
    global equipe
    co = indicesToCoords(indXr, indYr)
    pieceProchaine = Shogi_Modele.plateau[indYr][indXr]
    # Capture éventuelle
    if pieceProchaine != '' :
        if not pieceN.memeEquipe(pieceProchaine.equipe):
            if pieceProchaine.nom == 'r':
                finDep()
                return
            else:
                capturerPiece(pieceProchaine, indXr, indYr)
                equipe = changerEquipe(equipe)
    else:
        equipe = changerEquipe(equipe)
                

    Shogi_Modele.plateau[indYr][indXr], Shogi_Modele.plateau[indY][indX] = Shogi_Modele.plateau[indY][indX], Shogi_Modele.plateau[indYr][indXr]
    pieceN.replacer(co[0], co[1])
    
    
    
    global botDifficulte
    if botDifficulte == 'easy' and equipe == 'A':
        
        jouerFacile() 
     
def creerBouton(text, command):
    return Button(fond, text=text, command=command,
                    activebackground=coulActive, 
                    activeforeground=coulTexte,
                    bd=3,
                    bg=coulFondBouton,
                    cursor="hand2",
                    height=largeurBouton,
                    overrelief="raised",
                    width=longueurBouton,
                    font=("Helvetica", int(hauteur/80)))

def modifierVue(liste, etat):
    if fond.itemcget(liste[0], 'state') != etat:
        if etat == "normal":
            diff = 0
            for item in liste:
                try:
                    item.place(x = largeur//2, y = (hauteur/2 + diff*sepBouton), anchor="n")
                    diff += 1
                except:
                    fond.itemconfig(item, state=etat)
        else:
            for item in liste:
                try:
                    item.place_forget()
                except:
                    fond.itemconfig(item, state=etat)