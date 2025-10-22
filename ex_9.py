# Leitura dos dados do usuário
print("="*65)
print("Converter dias, horas, minutos e segundos para segundos")
print("="*65)
dias = int(input("Digite a quantidade de dias: "))
horas = int(input("Digite a quantidade de horas: "))
minutos = int(input("Digite a quantidade de minutos: "))
segundos = int(input("Digite a quantidade de segundos: "))

# Cálculo do total em segundos
total_segundos = (dias * 24 * 60 * 60) + (horas * 60 * 60) + (minutos * 60) + segundos

# Exibição do resultado
print("!"+"="*65+"!")
print("|"+"O total em segundos é: %5.2f" %total_segundos+" "*33 +"|")
print("!"+"="*65+"!")
print ("fim")