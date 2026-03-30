def drawBoard(position):
    print("  x  y  z") 
    for i in range(len(position)):
        print(i+1, end=" ")
        for j in position[i]:
            if j not in ["x","o"]:
                j="-"
            print(j,end="  ")  
        print("\n") 
def playGame():
    global gameOver,xTurn,turnCount,position
    position=[["x1","y1","z1"],["x2","y2","z2"],["x3","y3","z3"]]
    xTurn=True
    turnCount=0
    gameOver=False
    playerTurn()  
def checkWin(position):
    for i in position:
        if i[0]==i[1]==i[2]:
            return True     
    if (position[0][0]==position[1][1]==position[2][2]) or (position[2][0]==position[1][1]==position[0][2]):
        return True
    for i in range(2):
        if position[0][i]==position[1][i]==position[2][i]:
            return True    
    return False
def playerTurn():
    global gameOver,turnCount,xTurn,position
    if not gameOver:
        print("----------------------------------------------------------------------------")
        if turnCount<9:
            if xTurn:print("X PLAYER TURN")
            else:print("O PLAYER TURN")
            drawBoard(position)
            playerInput=input("Where do you want to play? Type the slot coordinates (e.g. \"x1\" or \"y3\"): ").lower()
            dupelicateMoveCounter=0
            for i in range(9):
                if playerInput in ["x1","y1","z1","x2","y2","z2","x3","y3","z3"] and not gameOver:
                    if playerInput==position[int((i-(i%3))/3)][i%3] and not gameOver:
                        if xTurn and not gameOver:
                            position[int((i-(i%3))/3)][i%3]="x"
                        elif not gameOver:
                            position[int((i-(i%3))/3)][i%3]="o"
                        if checkWin(position) and not gameOver:
                            gameOver=not gameOver
                            if xTurn:
                                print("X wins")
                                playerTurn()
                            else:
                                print("O wins")
                                playerTurn()
                            break
                        elif not gameOver:
                            xTurn=not xTurn
                            turnCount+=1
                            playerTurn()
                    elif not gameOver:
                        dupelicateMoveCounter+=1
                        if dupelicateMoveCounter==9:
                            print("please enter a valid move!")
                            playerTurn()
                elif not gameOver:
                    print("please enter a valid move!")
                    playerTurn()
        elif not gameOver:
            print("Its a tie!")
            gameOver=not gameOver
            playerTurn()
    else:
        if input("Play again? 'yes' or 'no' : ").lower() in ['y','yes']:
            playGame()
