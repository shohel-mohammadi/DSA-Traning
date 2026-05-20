# for i in range(1, 6):

#     if i == 3:
#         continue

#     print(i, 11 - i) 

i=1
j=10
while i<j:
    if i == 3:
        i=i+1
        j=j-1
        continue
    print(i,"\t",j)
    i=i+1
    j=j-1