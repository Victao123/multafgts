# Entrada de dados
tempo_servico = int(input("Digite o tempo de serviço em anos: "))
valor_fgts = float(input("Digite o valor do FGTS: R$ "))

# Verificação e cálculo da multa
if tempo_servico > 1:
    multa = 0.4 * valor_fgts
    print(f"A multa será de R$ {multa:.2f} (40% do FGTS)")
else:
    print("Não há multa rescisória, pois o tempo de serviço é igual ou inferior a 1 ano.")
