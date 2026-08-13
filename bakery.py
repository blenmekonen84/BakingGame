from cmu_graphics import *
import random

''' Some key Features that I have:
The different screens
The batter coming from the nozels and then going into the pan
The cake rising in the oven and also the bar moving to the right
to indicate that it is done as the cake rises
The layers of the cake adding 
The toppings
Also everytime you serve if you get it completely right
you get +20 points
if you do not you get pity points of just 10 coins
There is music and I uploaded images from the web to make characters
GRADING SHORTCUT: 
ON THE SCREEN that you put all the toppings 
PRESS C for instant match to order
'''

def start_onMouseMove(app, mouseX, mouseY):
    app.sound.play(loop=True)
def onAppStart(app):
    app.startScreen = True
    app.isSoundOn = True
    url = "cmu://1166136/46608555/Bah+Dop+Bop+-+Casa+Rosa's+Tulum+Vibes.mp3"
    app.sound = Sound(url)
    app.chefUrl = 'cmu://1166136/46516905/Adobe+Express+-+file+(2).png'
    app.chefX = 0 
    app.chefY= 0
    app.cyPerson = app.width/2 +95
    app.cxPerson = 450
    app.atCounter = False
    app.coins = 0
    app.round = 0
    app.orderTaken = False
    app.personUrl= 'cmu://1166136/46516779/Adobe+Express+-+file+(1).png'
    app.characters= ['cmu://1166136/46516779/Adobe+Express+-+file+(1).png', 'cmu://1166136/46519907/Screenshot+2026-04-19+210845+(1).png', 'cmu://1166136/46519881/Screenshot+2026-04-19+210725.png']
                     
    app.buttonUrl= 'cmu://1166136/46513391/Adobe+Express+-+file.png'
    app.trashUrl='cmu://1166136/46518092/860829+(1).png'
    
    app.flavors=['Strawberry', 'Vanilla', 'Chocolate', 'Matcha']
    app.frosting= ['Strawberry', 'Vanilla', 'Chocolate', 'Matcha']
    app.toppingOptions= ['Sprinkles', 'Strawberries', 'Chocolate Chips']
    app.berryUrl = 'cmu://1166136/46518551/three-cartoon-strawberries-with-green-leaves-on-white-background-vector.png'
    app.chocoUrl='cmu://1166136/46518629/chocolate-chip-clip-art-this-600nw-2573187963.png'
    app.sprinklesUrl = 'cmu://1166136/46518554/Screenshot+2026-04-19+164201.png'
    generateNewOrder(app)
    app.playerFlavor= None
    app.playerLayer = 0
    app.playerTopping= None
    app.cxBox = 0
    app.reactionOpacity = 0
    app.coinY = 280
    app.servePhase='sliding'
    app.totalCoins= 0
    app.playerFrosting = None
    
    #baking aspects here
    
    
def generateNewOrder(app):
    app.targetFlavor = random.choice(app.flavors)
    app.targetLayers = random.randint(1,3)
    app.targetTopping= random.choice(app.toppingOptions)
    app.targetFrosting = random.choice(app.frosting)
def generateNewPerson(app):
    app.personUrl = random.choice(app.characters)
def start_redrawAll(app):
    drawStart(app)

def drawStart(app):
    dotSpacing = 40
    dotRadius = 3
    
    
    #background
    drawRect(0,0, app.width, app.height, fill = 'lightPink')
    # ai helped with this but i understand it (used Gemini to help me stagger dots)
    for x in range(0, app.width + dotSpacing, dotSpacing):
        for y in range(0, app.height+dotSpacing, dotSpacing):
            spacing = (dotSpacing//2) if (y// dotSpacing)%2 ==0 else 0
            drawCircle(x+spacing, y, dotRadius, fill ='white')
    # ai helped create shadow but I understand it (was having issues with font being to skinny) (gemini)
    drawLabel('112 Cakery', app.width/2+2, 60+2, size= 55, font='cursive', bold= True, fill ='paleVioletRed')
    drawLabel('112 Cakery', app.width/2, 60, size = 55, font = 'cursive',bold=True, fill = 'hotPink', border=  'hotPink', borderWidth =1)
    #get started Button
    drawRect(app.width/2, app.height/2 + 100, 130 , 50, fill = 'pink', borderWidth=3, border = 'hotPink', align = 'center')
    drawLabel('Get Started', app.width/2, app.height/2 + 70 + 60/2, fill = 'white', bold= True, size= 15)
    drawStartCake(app, app.width/2, app.height/2+40)
    drawImage(app.buttonUrl, 360, 40, width=40, height=40, align='center')
def drawStartCake(app, x, y):
    drawOval(x,y, 180,40, fill ='white', border = 'lightGray')
    drawRect(x,y, 100, 60, fill = 'wheat', align= 'bottom', border ='tan')
    drawRect(x,y-55, 100, 10, fill='hotPink', align = 'bottom')
    drawRect(x, y-60, 70, 50, fill='seashell', align= 'bottom', border = 'tan')
    drawRect(x-50, y-60,8, 20, fill='hotPink')
    drawRect(x-30, y-60,8, 12, fill='hotPink')
    drawRect(x-10, y-60,8, 12, fill='hotPink')
    drawRect(x+10, y-60,8, 12, fill='hotPink')
    drawRect(x+25, y-60,8, 12, fill='hotPink')
    drawRect(x+42, y-60,8, 12, fill='hotPink')
    drawOval(x,y-115, 75, 20, fill = 'white')
    drawCircle(x-25,y-110, 8, fill='white')
    drawCircle(x+25, y-110, 8, fill='white')
    drawCircle(x, y-125, 8, fill = 'crimson')
def start_onMousePress(app, mouseX,mouseY):
    #get started button
    right = 135
    top = app.width/2 + 75
    bottom= 320
    left=  265
    rightSound = 340
    leftSound = 380
    topSound = 20
    bottomSound = 60
    if right <= mouseX <= left and top <= mouseY <= bottom:
        setActiveScreen('rules')
    elif rightSound <= mouseX <= leftSound and topSound <= mouseY <= bottomSound:
        if app.isSoundOn:
            app.sound.pause()
            app.isSoundOn = False
        else:
            app.sound.play(loop=True)
            app.isSoundOn=True
def rules_redrawAll(app):
    dotSpacing = 40
    dotRadius = 3
    drawRect(0,0, app.width, app.height, fill = 'lavenderBlush')
    
    for x in range(0, app.width + dotSpacing, dotSpacing):
        for y in range(0, app.height+dotSpacing, dotSpacing):
            spacing = (dotSpacing//2) if (y// dotSpacing)%2 ==0 else 0
            drawCircle(x+spacing, y, dotRadius, fill ='paleTurquoise')
    
    drawLabel('How To Play', app.width/2+2, 60+2, size= 55, font='cursive', bold= True, fill ='paleVioletRed')
    drawLabel('How To Play', app.width/2, 60, size = 55, font = 'cursive',bold=True, fill = 'hotPink', border=  'hotPink', borderWidth =1)
    
    # WRITE RULES HERE
    # CHOOSE Flavor and bake layers in the oven based on recipie
    # pour and bake
    # Add toppings and frosting
    # Then serve
    # maybe change the persons reaction  based on how correct it is
    # if completely wrong change url to mad customer?
    drawLabel('Choose flavor and bake layers in oven', 35, 150, fill= 'paleVioletRed', bold=True, size= 16, align= 'left', font= 'monospace')
    drawLabel('Add toppings and frosting', 35, 200, fill='paleVioletRed', bold=True, size=16, align='left', font= 'monospace')
    drawLabel('Serve to customer...(correctly)', 35, 250, fill='paleVioletRed', bold= True, size=16, align='left', font= 'monospace')
    
    drawCircle(20,150, 5, fill = 'paleVioletRed')
    drawCircle(20,200, 5, fill='paleVioletRed')
    drawCircle(20,250, 5, fill= 'paleVioletRed')
    # draw Circle next to each TO MAKE BULLET
    drawImage(app.buttonUrl, 360, 40, width=40, height=40, align='center')
    #make a cake that is adding layers as we take steps
    
    
    #Make button
    drawRect(app.width/2, app.height/2 + 150, 130, 50, fill='pink',borderWidth= 3, border= 'hotPink', align = 'center')
    drawLabel("Let's play",app.width/2, app.height/2+150, bold = True, fill = 'white', size= 15)
    
def rules_onMousePress(app, mouseX, mouseY):
    right= 135
    top = 325
    left = 265
    bottom= 375
    
    if right <= mouseX <= left and top <= mouseY <= bottom:
        setActiveScreen('mainGame')
    elif 340 <= mouseX <= 380 and 20 <= mouseY <= 60:
        if app.isSoundOn:
            app.sound.pause()
            app.isSoundOn = False
        else:
            app.sound.play(loop=True)
            app.isSoundOn=True

def mainGame_redrawAll(app):
    drawRect(0, 0, app.width, app.height/2+200, fill = 'lavenderBlush')
    drawRect(0, 250, app.width, 10, fill ='hotPink' )
    drawRect(0, 200, app.width, 10, fill ='hotPink' )
    
    drawRect(160, 50, 70, 80, fill= 'burlyWood')
    drawRect(165, 55, 25,30, fill='whiteSmoke')
    drawRect(200, 55, 25,30, fill='whiteSmoke')
    drawRect(165, 95, 25, 30, fill= 'whiteSmoke')
    drawRect(200, 95, 25, 30, fill= 'whiteSmoke')
    drawRect(50, 40, 70, 40, fill='seashell', border='powderBlue', borderWidth=2)
    drawLabel('112 Cakery', 85, 60, size=12, bold=True, fill='powderBlue')
    drawLine(50, 40, 85, 20, fill='powderBlue')
    drawLine(120, 40, 85, 20, fill='powderBlue')
    #tiny cakes
    
    #second Window
    drawRect(280, 50, 70, 80, fill= 'burlyWood')
    drawRect(285, 55, 25,30, fill='whiteSmoke')
    drawRect(320, 55, 25,30, fill='whiteSmoke')
    drawRect(285, 95, 25, 30, fill= 'whiteSmoke')
    drawRect(320, 95, 25, 30, fill= 'whiteSmoke')
    #ground
    drawRect(0, 330, app.width, 70, fill='pink',border='hotPink', borderWidth=4)
    drawRect(0, 330, app.width, 10, fill='hotPink')
    #counter
    drawRect(0,app.width/2+40, 100, 400, fill='seashell')
    drawRect(0, app.width/2 +40, 100, 20, fill='paleVioletRed')
    
    drawRect(360, 385, 80, 30, fill='white', border='hotPink', align='center')
    drawLabel('OPEN', 360, 385, fill='hotPink', bold=True, size=15)
    drawImage(app.personUrl,app.cxPerson, app.cyPerson, width = 175, height=200, align='center')
    drawImage(app.chefUrl, 50, 165, width=150, height= 150, align='center' )
    if app.atCounter == True and app.orderTaken == False:
        drawCircle(150, 180, 40, fill='seashell', border='cornflowerBlue', borderWidth=3)
        drawLabel('TAKE', 150, 170, bold=True, size=12, fill='royalBlue')
        drawLabel('ORDER', 150, 190, bold=True, size=12, fill='royalBlue')
    drawCircle(360, 10, 10, fill='gold', border= 'orange')
    drawCircle(355, 10, 10, fill='gold', border= 'orange')
    drawLabel(app.totalCoins, 380, 10, fill= 'gold', border= 'orange', size= 12)
def mainGame_onStep(app):
    if app.cxPerson > 150:
        app.cxPerson -=5
        app.atCounter= False
    else:
        app.atCounter= True

def mainGame_onMousePress(app, mouseX, mouseY):
    if 150 - 40 <= mouseX <= 150+40 and 180-40 <= mouseY <= 180+40:
        setActiveScreen('recepie')

def recepie_redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill= 'lavenderBlush')
    drawRect(app.width/2, app.height/2, 350, 320, fill= 'white', border = 'lightGray', align='center')
    drawLabel('RECIPE', app.width/2+1, 80+1, size= 40, font='cursive', bold= True, fill ='paleVioletRed')
    drawLabel("RECIPE", app.width/2, 80, size=40, font='cursive',bold=True, fill='hotPink')
    drawLine(60, 100, 350, 100, fill='lightPink', lineWidth=2)
    drawLabel(f'Flavor:{app.targetFlavor}', 60, 140, align='left', size=18, font='monospace')
    drawLabel(f'Layers:{app.targetLayers}', 60, 170, align='left', size=18, font='monospace')
    drawLabel(f'Topping:{app.targetTopping}', 60, 200, align='left', size=18,font='monospace')
    drawLabel(f'Frosting:{app.targetFrosting}', 60, 240, align='left', size= 18, font= 'monospace')
    drawRect(app.width/2, 300, 120, 40, fill='hotPink', align='center')
    drawLabel('Start Baking!', app.width/2, 300, fill='white', bold=True)
    for i in range(70, 340, 20):
        drawCircle(i, 55, 6, fill='pink')
        drawCircle(i, 345, 6, fill='pink')
def recepie_onMousePress(app,mouseX, mouseY):
    if 140 <= mouseX <=260 and 280 <= mouseY <= 320:
        setActiveScreen('batter')
        
def recepie2_redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill= 'lavenderBlush')
    drawRect(app.width/2, app.height/2, 350, 320, fill= 'white', border = 'lightGray', align='center')
    drawLabel('RECIPE', app.width/2+1, 80+1, size= 40, font='cursive', bold= True, fill ='paleVioletRed')
    drawLabel("RECIPE", app.width/2, 80, size=40, font='cursive',bold=True, fill='hotPink')
    drawLine(60, 100, 350, 100, fill='lightPink', lineWidth=2)
    drawLabel(f'Flavor:{app.targetFlavor}', 60, 140, align='left', size=18, font='monospace')
    drawLabel(f'Layers:{app.targetLayers}', 60, 170, align='left', size=18, font='monospace')
    drawLabel(f'Topping:{app.targetTopping}', 60, 200, align='left', size=18,font='monospace')
    drawLabel(f'Frosting:{app.targetFrosting}', 60, 240, align='left', size= 18, font= 'monospace')
    drawRect(app.width/2, 300, 120, 40, fill='hotPink', align='center')
    drawLabel('+ LAYER!', app.width/2, 300, fill='white', bold=True)
    for i in range(70, 340, 20):
        drawCircle(i, 55, 6, fill='pink')
        drawCircle(i, 345, 6, fill='pink')

def recepie2_onMousePress(app,mouseX, mouseY):
    if 140 <= mouseX <=260 and 280 <= mouseY <= 320:
        setActiveScreen('baking')

def batter_onAppStart(app):
    app.batterLevel= 0
    app.isPouring= False
    app.readyToBake= False
    app.inOven = False
    app.batter = None
    app.cr = 25
    app.panX= 200
    app.targetX= 200
    
    
def batter_redrawAll(app):
    drawRect(0,0,app.width, app.height, fill= 'aliceBlue')
    drawImage(app.trashUrl,30, 360, width=30, height= 30, align='center')
    drawRect(0, 40, 400, 50, fill='burlyWood', border='black')
    
    drawLabel('Choose Batter: (Hold Flavor Buttons)', 55, 25, bold= True, font= 'monospace', align='left')
    drawCircle(60, 65, 25, fill='lightPink', border='black')
    drawLabel('Strawberry', 60, 65, size= 9,bold= True)
    drawCircle(160, 65, app.cr, fill='sienna', border= 'black')
    drawLabel('Chocolate', 160, 65, bold=True, size=9, fill= 'black')
    drawCircle(255, 65, app.cr, fill='honeydew', border='black')
    drawLabel('Matcha', 255, 65, bold=True)
    drawCircle(340, 65, app.cr, fill='floralWhite', border='black')
    drawLabel('Vanilla', 340, 65, bold=True)
    

    if abs(app.panX - app.targetX) <= 5 and app.isPouring and app.batterLevel <40:
        drawLine(app.targetX, 90, app.panX, 270- app.batterLevel,fill= app.color,lineWidth= 10)

    drawRect(app.panX, 250, 100, 50, fill='gray', align='center')

    
    if app.batterLevel > 0:
        #figure how to pure and then bake
        drawRect(app.panX, 275, 90, app.batterLevel, fill= app.color, align='bottom', border='black', borderWidth=.5)
    
    
    drawRect(200, 350, 150, 40, fill='cornflowerBlue',align='center')
    drawLabel('PUT IN OVEN', 200, 350, fill='white', bold= True)
    drawRect(365, 355, 70, 100, fill='white', border='lightGray', align='center')
    #recepie
    drawLabel('SEE', 365, 350, size=16, fill='plum', font='monospace', border='orchid')
    drawLabel('RECEPIE', 365, 367, size=15, fill='plum', font='monospace', border='orchid')
    
def batter_onMousePress(app, mouseX, mouseY):
    
    if distance(mouseX, mouseY, 60 ,65) < 25:
        app.playerFlavor='Strawberry'
        app.color= 'lightPink'
        app.isPouring= True
        app.targetX = 60
    elif distance(mouseX, mouseY,160, 65) < 25:
        app.playerFlavor= 'Chocolate'
        app.color='sienna'
        app.isPouring= True
        app.targetX= 160
    elif distance(mouseX, mouseY, 255, 65) < 25:
        app.playerFlavor= 'Matcha'
        app.color = 'honeydew'
        app.isPouring= True
        app.targetX= 255
    elif distance(mouseX, mouseY, 340, 65) < 25:
        app.playerFlavor = 'Vanilla'
        app.color= 'floralWhite'
        app.isPouring= True
        app.targetX=340
    elif 125 <= mouseX <= 275 and 330 <= mouseY <= 370:
        app.isBaking= True
        app.baking = 1
        app.cakeDone = False
        setActiveScreen('oven')
        app.batterLevel= 0
        app.isPouring= False
        app.readyToBake= False
        app.inOven = False
        app.batter = None
        app.cr = 25
        app.panX= 200
        app.targetX= 200
    elif 330 <= mouseX <= 400 and 305 <= mouseY <= 400:
        setActiveScreen('recepie')
    elif 15 <= mouseX <= 45 and 345 <= mouseY <= 375:
        app.batterLevel= 0
        app.isPouring= False
        app.readyToBake= False
        app.inOven = False
        app.batter = None
        app.cr = 25
        app.panX= 200
        app.targetX= 200
        
    

def batter_onMouseRelease(app, mouseX, mouseY):
    app.isPouring= False
def batter_onMouseRelease(app, mouseX, mouseY):
    app.isPouring = False

    if app.batterLevel >= 100:
        app.readyToBake = True

def batter_onStep(app):
    if abs(app.panX- app.targetX) > 5:
        if app.panX < app.targetX:
            app.panX += 10
        else:
            app.panX -=10
    elif app.isPouring and app.playerFlavor != None:
            if app.batterLevel < 40:
                app.batterLevel += 2

def oven_onAppStart(app):
    app.baking = 1
    app.isBaking = True
    app.cakeDone = False
    


def oven_redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill='slateGray')
    drawRect(50, 100, 300, 200, fill='black', border='silver', borderWidth= 10)
    
    if app.playerFlavor != None:
        drawRect(200, 250, 120, 40 + (app.baking*.5), fill= app.color, align = 'bottom', border='white')
    drawRect(100, 330, 200, 20, fill=None, border = 'white')
    bar = 'lime' if app.cakeDone else 'lightSalmon'
    drawRect(100, 330, app.baking*5 , 20, fill= bar)
    if app.cakeDone:
        drawLabel('Done! Click topping button to go to toppings!', 200, 60, fill= 'lime', bold= True)
    # drawLabel(f'Baking Layer')
    drawRect(50, 30, 80, 35, fill='lightSalmon', border='coral', align='center')
    drawLabel('+ LAYER', 50, 30, size=12, bold=True, fill='white')
    drawRect(350, 30, 80, 35, fill='lightSalmon', border='coral', align='center')
    drawLabel('TOPPINGS', 350, 30, size=12, bold=True, fill='white')
    
    
def oven_onStep(app):
    if app.isBaking and app.baking < 40:
        app.baking += 2
        if app.baking >= 40:
            app.cakeDone= True
            app.isBaking = False

def oven_onMousePress(app, mouseX, mouseY):
    if app.cakeDone:
        app.playerLayer += 1
        #bug
        app.baking = 1
        app.cakeDone = False
        app.isBaking = False
        setActiveScreen('batter')
    if 10 <= mouseX <= 90 and 10 <= mouseY <=50:
        setActiveScreen('batter')
        app.baking = 1
        app.isBaking = True
        app.cakeDone = False
    if 310 <= mouseX <= 390 and 10 <= mouseY <= 50:
        setActiveScreen('baking')
        app.baking = 1
        app.isBaking = True
        app.cakeDone = False
        app.color = 'white'
def baking_redrawAll(app):
    drawRect(0, 0, app.width, app.height, fill='lavender')
    #plate
    drawOval(app.width/2-10,app.width/2+60, 180,40, fill ='white', border = 'lightGray')
    #recepie in corner
    drawRect(365, 50, 70, 100, fill='white', border='lightGray', align='center')
    #recepie
    drawLabel('SEE', 365, 40, size=16, fill='plum', font='monospace', border='orchid')
    drawLabel('RECEPIE', 365, 57, size=15, fill='plum', font='monospace', border='orchid')
    #Should I add like a recepie line
    
    drawLabel('Toppings',60, 30, fill='navy', font='monospace')
    #working on the flavors and layers
    drawCircle(60, 135, 30, fill='white', border='orchid', borderWidth=2)
    drawLabel('Sprinkles', 60, 135, size=10, bold=True, fill= 'navy')
    
    drawCircle(60, 70, 30, fill='white', border='crimson', borderWidth=2)
    drawLabel('Berries', 60, 70, size=10, bold =True, fill='navy' )
    
    drawCircle(60, 200, 30, fill='white', border='sienna', borderWidth=2)
    drawLabel('Choco', 60, 200, size=10, bold=True, fill='navy')
    
    drawLabel('Frosting:', 340, 130, fill='navy', font='monospace')
    drawRect(340, 160,70, 30, fill='lightPink', border='hotPink', align='center')
    drawLabel('Strawberry', 340, 160, size= 11, fill='white', bold= True, font='monospace')
    drawRect(340, 200, 70, 30, fill= 'sienna', border='black', align='center')
    drawLabel('Chocolate', 340, 200, fill='white', size=11, bold=True, font='monospace')
    drawRect(340, 240, 70, 30, fill='mediumSeaGreen', border='seaGreen',align='center')
    drawLabel('Matcha',340, 240, fill='white', bold= True, size= 11, font='monospace')
    drawRect(340, 280, 70, 30, fill= 'seashell', border='mistyRose', align='center')
    drawLabel('Vanilla', 340, 280, fill= 'silver', bold= True, font='monospace', size= 11)
    
    
    drawRect(60, 290, 80, 35, fill='lightSalmon', border='coral', align='center')
    drawLabel('+ LAYERS', 60, 290, size=12, bold=True, fill='white')
    drawRect(360, 380, 80, 40, fill='mintCream', border='turquoise', align='center')
    drawLabel('SERVE', 360, 380, size=12, bold=True, fill='lightSkyBlue')
    
    drawImage(app.trashUrl,60, 360, width=30, height= 30, align='center')
    

    # cake
    for i in range(app.playerLayer):
        color1= 'wheat'
        if app.playerFlavor == 'Strawberry':
            color1 = 'lightPink'
        elif app.playerFlavor == 'Chocolate':
            color1 = 'sienna'
        elif app.playerFlavor =='Matcha':
            color1 = 'honeydew'
        elif app.playerFlavor == 'Vanilla':
            color1 = 'floralWhite'
        drawRect(190, 260 - (i*40), 100 -(i*10), 40, fill= color1, align='bottom', border= 'tan')
        if app.playerFrosting != None:
            color2= 'wheat'
            if app.playerFrosting == 'Strawberry':
                color2 = 'lightPink'
            elif  app.playerFrosting == 'Chocolate':
                color2 = 'sienna'
            elif app.playerFrosting =='Matcha':
                color2 = 'honeydew'
            elif app.playerFrosting == 'Vanilla':
                color2 = 'floralWhite'
            drawRect(190, 230-(i*40), 100-(i*10), 20, fill= color2, border= 'white', align='bottom')
    # drawToppingsOnCake() 
    topOfCake= 260 - (app.playerLayer * 40)
    if app.playerTopping != None and app.playerLayer >0 :
        if app.playerTopping == 'Strawberries':
            drawImage(app.berryUrl, 190, topOfCake-5, width=50, height=40, align='center')
        if app.playerTopping =='Chocolate Chips':
            drawImage(app.chocoUrl, 190, topOfCake+10, width=40, height= 30, align='center')
        if app.playerTopping == 'Sprinkles':
            drawImage(app.sprinklesUrl, 190, topOfCake+10, width= 70, height=50, align='center')

def distance(x0, y0, x1,y1):
    return ((x1-x0)**2+(y1-y0)**2)**.5
    
def baking_onMousePress(app, mouseX, mouseY):
    if distance(mouseX, mouseY, 60,70) <30:
        app.playerTopping= 'Strawberries'
    if distance(mouseX, mouseY, 60, 135) <30:
        app.playerTopping='Sprinkles'
    if distance(mouseX, mouseY, 60, 200) < 30:
        app.playerTopping = 'Chocolate Chips'
    if 305 <= mouseX <= 375 and 145 <= mouseY <= 175:
        app.playerFrosting = 'Strawberry'
    if 305 <= mouseX <= 375 and 185<= mouseY <= 215:
        app.playerFrosting = 'Chocolate'
    if 305 <= mouseX <= 375 and 225 <= mouseY <= 255:
        app.playerFrosting= 'Matcha'
    if 305 <= mouseX <= 375 and 265 <= mouseY <= 295:
        app.playerFrosting = 'Vanilla'
       
    if 20<= mouseX <=100 and 273 <= mouseY <=308:
        setActiveScreen('batter')
    if 45 <= mouseX <= 75 and 345 <= mouseY <= 375:
        app.playerLayer = 0
        app.playerTopping= None
        app.playerFlavor = None
    if 330 <= mouseX<= 400 and 0<= mouseY<=100:
        setActiveScreen('recepie2')
    if 320<= mouseX <= 400 and 360 <= mouseY <= 400:
        setActiveScreen('serve')

def baking_onKeyPress(app, key):
    if key =='c':
        app.playerFlavor = app.targetFlavor
        app.playerLayer = app.targetLayers
        app.playerTopping = app.targetTopping
        app.playerFrosting = app.targetFrosting


def serve_redrawAll(app):
    drawRect(0,0,app.width, app.height, fill= 'lavenderBlush')
    drawImage(app.personUrl, app.width/2, app.height/2-20, width= 300, height=300, align='center')
    drawRect(0, app.width/2+20, 400, 200, fill='seashell')
    drawRect(0, app.width/2+20, 400, 20, fill='paleVioletRed')
    drawRect(app.cxBox, 330, 150, 80, fill='white', border='lightPink', align='center')
    drawRect(app.cxBox, 315, 150, 20, fill='lightPink', align='center')
    drawLabel('112 Cakery', app.cxBox, 335, fill= 'hotPink', size=12, bold= True)
    
    if app.servePhase != 'sliding':
        reacting = 'I love it!' if ((app.playerFlavor == app.targetFlavor) and (app.playerTopping == app.targetTopping) and (app.playerLayer == app.targetLayers)) else 'Hmm...'
        drawCircle(300, 150, 40, fill='white', border='lightGray', opacity= app.reactionOpacity)
        drawLabel(reacting, 300, 150, size=12, bold = True, opacity= app.reactionOpacity)
    drawRect(340, 280, 50, 50, fill='skyBlue', opacity=40, border= 'white')
    if app.servePhase =='tipping':
        drawCircle(365, app.coinY, 8, fill='gold', border='orange')
        if reacting == 'I love it!':
            drawCircle(370, app.coinY, 8, fill='gold', border='orange')
            drawCircle(375, app.coinY, 8, fill='gold', border='orange')
    drawRect(360,380, 80, 40, fill = 'honeydew', border= 'aquamarine', align='center')
    drawLabel('Next Order!', 360, 380, bold= True, fill= 'skyBlue')
    
def serve_onStep(app):
    if app.servePhase == 'sliding':
        if app.cxBox < 190:
            app.cxBox += 15
        else:
            app.servePhase = 'reacting'
    elif app.servePhase =='reacting':
        if app.reactionOpacity < 100:
            app.reactionOpacity += 5
        else:
            app.servePhase = 'tipping'
    elif app.servePhase == 'tipping':
        if app.coinY < 320:
            app.coinY += 5
            
def serve_onMousePress(app, mouseX, mouseY):
    if 320 <= mouseX <= 400 and 360 <= mouseY <= 400:
        setActiveScreen('mainGame')
        if (app.playerFlavor == app.targetFlavor) and (app.playerTopping == app.targetTopping) and (app.playerLayer == app.targetLayers):
            app.totalCoins += 20
        else:
            app.totalCoins+= 10
        
        if app.totalCoins >= 100:
            setActiveScreen('gameOver')
            
        generateNewPerson(app)
        app.playerFlavor= None
        app.playerLayer = 0
        app.playerTopping= None
        app.cxBox = 0
        app.reactionOpacity = 0
        app.coinY = 280
        app.servePhase='sliding'
        app.cxPerson = 450
        generateNewOrder(app)
        app.round += 1
        app.playerFrosting = None
        
def gameOver_redrawAll(app):
    drawRect(0,0, app.width, app.height, fill= 'lightPink')
    drawLabel('Shift Complete!', app.width/2, app.width/2, size= 50, font='cursive', bold= True, fill='white')
    
    drawRect(app.width/2, 360, 150, 40, fill= 'hotPink', align= 'center', border= 'white')
    drawLabel('Replay!', app.width/2, 360, fill='white', bold = True)

def gameOver_onMousePress(app, mouseX, mouseY):
    if 125 <= mouseX <= 275 and 340 <= mouseY <= 380:
        app.totalCoins= 0
        setActiveScreen('start')

def main():
    runAppWithScreens(initialScreen= 'start')

main()
