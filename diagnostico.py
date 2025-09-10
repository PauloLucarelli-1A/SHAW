febre=input("Você esta com febre? (s/n)")
if febre=="s":
    dor_de_cabeca=input("Você esta com dor de cabeça? (s/n)")
    if dor_de_cabeca=="s":
        print("possivel diagnóstico: Gripe.")
    else:
        print("Possivel diagnóstico: Infecção leve.")
else:
    coriza=input("Você está com coriza? (s/n)")
    if coriza=="s":
        print("Possivel resfriado commun.")
    else:
        print("Possivel diagnóstico: Estado norma ou outra condição.")