# Operadores Logicos

# AND
print(True and True) # Si ambos son verdaderos = True
print(True and False) # Si uno es falso = False
print(False and True) # Si uno es falso = False
print(False and False) # Si ambos son falsos = False

# OR
print(True or True) # Si ambos son verdaderos = True
print(True or False) # Si uno es verdadero = True
print(False or True) # Si uno es verdadero = True
print(False or False) # Si ambos son falsos = False

# NOT
print(not True) # Si es verdadero = False
print(not False) # Si es falso = True

# Ejercicio AND
print(5>3 and 2<4) #True
print(5>3 and 5<4) #False
print(2>3 and 2<4) #False
print(2>3 and 5<4) #False

# Ejercicio OR
print(3==3 or 2<4) #True
print(2<=2 or 3!=3) #True
print(2!=2 or 5<10) #True
print(10<5 or 5==6) #False

# NOT
print(not 2==2) # Si es verdadero = False
print(not 2>3) # Si es falso = True