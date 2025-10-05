ATT,COMP,YDS,TD,INT=map(int,input().split())
C=max(0,min(2.375,((COMP/ATT)*100-30)/20))
Y=max(0,min(2.375,((YDS/ATT)-3)*0.25))
T=max(0,min(2.375,(TD/ATT)*20))
I=max(0,min(2.375,(2.375-((INT/ATT)*25))))
passerrating=((C+Y+T+I)/6)*100
print(passerrating)