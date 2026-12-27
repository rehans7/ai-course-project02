import csv
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df=pd.read_csv("day02_usage.csv")
days=df["Day"].to_numpy()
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

names=np.array(["Chat","Video","Study","Games"])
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

tot=cht+vid+std+game
chtshrs=(cht/tot)*100
vidshrs=(vid/tot)*100
stdshrs=(std/tot)*100
gameshrs=(game/tot)*100

data=df[["Chat","Video","Study","Games"]].to_numpy()
sum_per_app=data.sum(axis=0)
sum_per_day=data.sum(axis=1)
mean_per_app=data.mean(axis=0)
mean_per_day=data.mean(axis=1)
max_per_app=data.max(axis=0)
max_per_day=data.max(axis=1)
min_per_app=data.min(axis=0)
min_per_day=data.min(axis=1)

winAppPerDay=names[data.argmax(axis=1)]
uniArr,count=np.unique(winAppPerDay,return_counts=True)
winDays=dict(zip(uniArr,count))


eachDayPercent=data/sum_per_day[:,None]*100
dataByColMax=data/data.max(axis=0)

weekend=(df["Day"]%7==6) | (df["Day"]%7==0)
weDays=df[weekend][names].to_numpy().mean(axis=0)
weDays=df[~weekend][names].to_numpy().mean(axis=0)
print(weDays)

busyDay,busyDayMin=sum_per_day.argmax()+1,sum_per_day[sum_per_day.argmax()]
print(data[:,2])

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(27,10))
for i in range(len(names)):
    ax1.plot(days,data[:,i],label=names[i],marker="o")
ax1.legend(ncol=len(names),frameon=False)
ax1.set_title("30-Day Apps Data per Day")
ax1.set_xlabel("Days")
ax1.set_ylabel("Minutes")
ax1.annotate(f'Busiest Day:{busyDayMin} Minutes',xy=(busyDay,data[busyDay-1].max()),xytext=(busyDay+2,data[busyDay].max()+2),arrowprops=dict(arrowstyle="->"))
print(data[busyDay])
print(data[busyDay].max())
fig.savefig("charts/img1.png",dpi=100)
