X,Y,N=map(int,input().split())
rub1=X*N
cop1=Y*N
rub=rub1+(cop1//100)
cop=cop1%100
print(rub, 'руб. ', cop, 'коп. ')
