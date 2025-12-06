import random
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/swg/")
def swg(swg: str):
    computer = random.choice ([-1, 0 , 1])
    youDict = {"s": 1 , "w": -1, "g": 0 }
    reverseDict = {1: "Snake", -1:"Water", 0: "Gun"}   
    you = youDict[swg]

    if (computer == you):
        return {"result" : "It's Draw!", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
        
    else:
        if (computer == -1 and you == 1):
            return {"result" : "Ypu WIn", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
            
        elif (computer == -1 and you == 0 ):
            return {"result" : "You Lose!", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
            
        elif (computer == 1 and you == -1 ):
            return {"result" : "You didn't win, you didn't make a draw", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
            
        elif (computer == 1 and you == 0 ):
            return {"result" : "you made the computer lose", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]} 
                
        elif (computer == 0 and you == -1 ):
            return {"result" : "you made the computer lose", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
            
        elif (computer == 0 and you == 1 ):
            return {"result" : "you fucked up bro", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}
        else:
            return {"result" : "Kuch galat ho gaya", "computer_move": reverseDict[computer], "your_move" : reverseDict[you]}