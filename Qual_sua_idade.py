print("Voce é criança ou adolecente ?")# Nesse projeto vamos decobrir baseado em sua idade a que faixa etaria ele pertence.
idade= int(input("Digite a sua idade a baixo \n"))

if idade <= 10:
    print("Voce é criança")
elif idade <18:
    print("Voce é adolecente")
elif idade <60:
    print("Voce é adulto")
else:
    print("voce é idoso")
    