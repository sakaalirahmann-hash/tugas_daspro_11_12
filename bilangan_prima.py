z = int(input("masukkan angka : "))

if z<=1 :
  print("bukan prima")
else :
 pr = True
 for k in range(2,z) :
    if z % k ==0:
         pr=False

 if pr==True :
    print("prima")
 else:
  print("bukan prima")