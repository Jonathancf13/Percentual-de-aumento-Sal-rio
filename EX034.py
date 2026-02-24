sal=float(input("Digite o valor do salário: "))
print(f"O valor do salário é de R${sal}")

def calculadora(sal):
    if sal >= 1250.00:
        x = sal * 0.10
        soma= sal + x 
        print(f"O  valor do aumento foi de R${soma}")
    else:
        x = sal * 0.15
        soma2= sal + x
        print(f"O valor do aumento foi de R${soma2}")

calculadora(sal)