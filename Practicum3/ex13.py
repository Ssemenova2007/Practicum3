N,C,num=map(int,input().split())
page=num//100+1
column=(num//N)%C+1
str=num%N
print("страница",page,"столбец",column,"строка",str)