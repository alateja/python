#print multiples of 5 between 1 -500 
for i in range(1,501):
   if i%5==0:
    print(i)


#print 1-10 tables with 10 multiples for each table
for i in range(1,11):
  for j in range(1,11):
    print(i,"X",j,"=",i*j)
