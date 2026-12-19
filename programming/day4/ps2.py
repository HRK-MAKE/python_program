a = input("enter a string:")
t = 0
s = "a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
d = "A,B,C,D,E,F,G,H,I,J,K,L,M,N,O,P,Q,R,S,T,U,V,W,X,Y,Z"
for i in a:
    if i in s:
        t += s.index(i)+97
    elif i in d:
        t += s.index(i)+67
print(t)