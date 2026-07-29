numero1 = float(input("Digite o primeiro numero"))
numero2 = float(input ("digite o segundo numero")) 
operador = (input("Escolha um operador (+,-,*,/)")) 

if operador == "+":
    print("resultado: ", numero1 + numero2)

elif operador == "-":
    print("resultado: ", numero1 - numero2)

elif operador == "*":
    print("resultado: ", numero1 * numero2) 

elif operador == "/":
  if numero2 != 0:
    print("resultado: ", numero1 / numero2)
  else:
     print("Divisão por Zero, Resultado Ivalido")
else:
   print("Operador Ivalido!")