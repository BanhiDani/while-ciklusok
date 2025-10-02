def kettoparos(x, y):

    if y < x:
         a = y 
         y = x
         x = a 

    cv = x

    while (cv <= y):
            if cv % 2 == 0:
                if (cv == y):
                    print(cv, end=" ")
                else:
                    print(cv, end=", ")
            cv += 1    
        
    print("\n")
    print("Itt a ciklus vége")



def kettes_fel(x, y):

    if x <= 0 or y <= 0:
         print("0 vagy negatív szám nem vonható gyök alá")
    else:

        if y < x:
            a = y 
            y = x
            x = a 
        cv = x
        while (cv <= y):
            
            if cv % (cv ** 0.5) == 0:
                print(cv)
            cv += 1
        print("\n")
        print("Ciklus vége")


def osztok():
    szam =int(input())
    cv = 1
    while cv <= szam:
        if szam % cv == 0:
            print(cv)


def prim_szamok(szam):
    cv = 1
    primdb = 0
    while cv <= szam:
        if szam % cv == 0:
            primdb += 1
        cv += 1
    print("az osztók száma: ", primdb)
    if primdb == 2:
        return True
    else:
        return False
    
eredmeny = prim_szamok(89)

print(eredmeny)
    
def primek(n):
    cv = 1
    while cv > n:
        if (primek(cv)):
            print(cv)
        cv += 1

     

 
    


