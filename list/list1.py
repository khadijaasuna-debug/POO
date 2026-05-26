l= [61,'567',3,'L',1,'f']
print(l[0:3])
print(l[1:])
print(l[:4])

for i in range(len(l)):
    L1 =l[0:6]
    l2 =l[0:3]
    l3 =l[3:]
print(L1)
print(l2)
print(l3)

lis=[[1,2,3,4],[5,6],[7,10,9]]


Somme=0
for i in range(len(lis)):
    Somme+=sum(lis[i])
print(Somme)