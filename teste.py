import json

numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um número: "))

calculadora = {
    "soma": numero1+numero2,
    "subtracao": numero1-numero2,
    "multiplicacao": numero1*numero2,
    "divisao": numero1/numero2
}

print(json.dumps(calculadora, indent=4))




