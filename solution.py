import csv
import pandas as pd
import numpy as np

df=pd.read_csv("day02_usage.csv")
cht=df["Chat"].to_numpy()
vid=df["Video"].to_numpy()
std=df["Study"].to_numpy()
game=df["Games"].to_numpy()

chtMins=cht.sum()
vidMins=vid.sum()
stdMins=std.sum()
gameMins=game.sum()

chtAvg=cht.mean().round(2)
vidAvg=vid.mean().round(2)
stdAvg=std.mean().round(2)
gameAvg=game.mean().round(2)

stuGamDiff=std-game
print(int(stuGamDiff.argmax())+1,stuGamDiff.max())
print(int(stuGamDiff.argmin())+1,stuGamDiff.min())

maxPerDay=df.idxmax(axis=1).to_numpy()
print(maxPerDay)

names=["Chat","Video","Study","Games"]
winners=[]
for i in range(len(cht)):
    temp=[cht[i],vid[i],std[i],game[i]]
    act=names[0]
    maxi=temp[0]
    for j in range(4):
        if temp[j]>maxi:
            maxi=temp[j]
            act=names[j]
    winners.append(act)
print(winners)

tot=cht+vid+std+game
chtshrs=(cht/tot)*100
vidshrs=(vid/tot)*100
stdshrs=(std/tot)*100
gameshrs=(game/tot)*100

