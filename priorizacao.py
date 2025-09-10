severidade=int(input("Digite o nivel da severidade de 1 a 5: "))
prioridade=int(input("Digite o nivel da probabilidade de 1 a 5: "))
if severidade >3 and prioridade >3:
    print("Risco de alta prioridade.")
elif severidade >3 or prioridade >3:
    print("Risco de media prioridade.")