n= 37
N = 0
essais=0
while N!=n:
    N = int(input("donner un nombre"))
    essais += 1
    if N !=n:
        print("ton Nombre : ",N)
        if N <n:
            print("Trop Petit")
        else:
            print("Trop Grand")    
    elif N==n:     
        print("Ton nombre est: ",N)  
        print("Bravoo,trouvé en",essais,"essais") 

