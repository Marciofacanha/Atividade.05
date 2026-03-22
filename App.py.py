Aparelho = input("Digite o nome do aparelho: ")
Potencia  = float(input("Digite a potencia em watts: "))
HorasDia = float(input("Digite o consumo diario em horas: "))

consumoMensal = ( Potencia * HorasDia * 30 ) / 1000

print ("Nome do aparelho" , Aparelho)
print ("Consumo mensal" , consumoMensal)

custo = consumoMensal * 0.75

print("Custo estimado:  " , custo)

input("Pressione Enter para sair...")